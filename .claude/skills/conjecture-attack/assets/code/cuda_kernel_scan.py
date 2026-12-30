"""cuda_kernel_scan.py: exact scan of n <= N with a hand-written CUDA C kernel (CuPy RawKernel).

Use this instead of gpu_batch_scan.py when you need one of these:
- 64-bit moduli: the kernel uses Montgomery multiplication with __umul64hi, so odd n can go
  up to 2^63 (NVRTC on Windows rejects unsigned __int128 division);
- per-candidate branching or loops, such as early exits or Miller-Rabin;
- speed: one fused kernel instead of many tensor operations.

The kernel is compiled at runtime by NVRTC, so neither nvcc nor Visual C++ is needed.
Setup (once):  python -m pip install "cupy-cuda12x[ctk]"

Worked example: count the base-2 Fermat pseudoprimes, i.e. odd composite n with
2^(n-1) = 1 (mod n). A kernel thread takes one odd n, runs the Fermat test, and on a
pass runs deterministic Miller-Rabin (12 prime bases, exact for all n < 2^63) to rule out
primes. Hits are appended with atomicAdd and cross-checked on the CPU with sympy.
Counts checked by this script: 2057 below 10^8, 5597 below 10^9, 14884 below 10^10.
64-bit check: the window 3825123056546412051..3825123056546414051 gives exactly one hit,
3825123056546413051 (a strong pseudoprime to bases 2..23, rejected as prime by base 29+).
Timings on an RTX 5060 Laptop GPU: 10^9 in 4.7 s, 10^10 in 49 s.

Run:  python cuda_kernel_scan.py N [chunk] [start]   e.g.  python cuda_kernel_scan.py 1e10
      (start scans only [start, N], e.g. a window near 2^62 to test 64-bit arithmetic)
"""
import sys, time, random
import cupy as cp

SRC = r'''
typedef unsigned long long u64;
// Montgomery arithmetic mod odd n < 2^63 (NVRTC on Windows has no 128-bit %).
struct Mont { u64 n, ninv, one, r2; };
__device__ __forceinline__ u64 redc(u64 lo, u64 hi, const Mont& M) {
    u64 m = lo * M.ninv;                        // ninv = -n^{-1} mod 2^64
    u64 t = hi + __umul64hi(m, M.n) + (lo != 0);
    return t >= M.n ? t - M.n : t;
}
__device__ __forceinline__ u64 mmul(u64 a, u64 b, const Mont& M) { return redc(a * b, __umul64hi(a, b), M); }
__device__ Mont mont_init(u64 n) {
    Mont M; M.n = n;
    u64 inv = n;                                // Newton: inv = n^{-1} mod 2^64
    for (int i = 0; i < 6; i++) inv *= 2 - n * inv;
    M.ninv = 0 - inv;
    M.one = (0 - n) % n;                        // 2^64 mod n
    u64 x = M.one;
    for (int i = 0; i < 64; i++) { x <<= 1; if (x >= n) x -= n; }
    M.r2 = x;                                   // 2^128 mod n
    return M;
}
__device__ __forceinline__ u64 to_m(u64 a, const Mont& M) { return mmul(a % M.n, M.r2, M); }
__device__ u64 mpow(u64 bm, u64 e, const Mont& M) {   // bm in Montgomery form; result too
    u64 r = M.one;
    while (e) { if (e & 1) r = mmul(r, bm, M); bm = mmul(bm, bm, M); e >>= 1; }
    return r;
}
__device__ bool is_prime(u64 n) {            // deterministic Miller-Rabin, odd n < 2^63
    const u64 P[12] = {2,3,5,7,11,13,17,19,23,29,31,37};
    for (int i = 0; i < 12; i++) { if (n % P[i] == 0) return n == P[i]; }
    Mont M = mont_init(n);
    u64 mone = n - M.one;                       // -1 in Montgomery form
    u64 d = n - 1; int s = 0; while (!(d & 1)) { d >>= 1; s++; }
    for (int i = 0; i < 12; i++) {
        u64 x = mpow(to_m(P[i], M), d, M);
        if (x == M.one || x == mone) continue;
        bool comp = true;
        for (int r = 1; r < s; r++) { x = mmul(x, x, M); if (x == mone) { comp = false; break; } }
        if (comp) return false;
    }
    return true;
}
extern "C" __global__ void scan(u64 lo, u64 count, u64* hits, unsigned int* nhits, unsigned int cap) {
    u64 i = (u64)blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= count) return;
    u64 n = lo + 2 * i;                       // odd n only
    if (n < 3) return;
    // ---- predicate: adapt this block ----
    Mont M = mont_init(n);
    if (mpow(to_m(2, M), n - 1, M) != M.one) return;   // 2^(n-1) = 1 mod n
    if (is_prime(n)) return;
    // -------------------------------------
    unsigned int k = atomicAdd(nhits, 1u);
    if (k < cap) hits[k] = n;
}
'''


def num(x):
    """Exact integer from '1e10', '12345' or '0x1000' (float() would round large values)."""
    try:
        return int(x, 0)
    except ValueError:
        m, _, e = x.lower().partition('e')
        return int(m) * 10 ** int(e) if e else int(float(x))


def main():
    N = num(sys.argv[1])
    chunk = num(sys.argv[2]) if len(sys.argv) > 2 else 1 << 26   # odd numbers per launch
    kern = cp.RawKernel(SRC, 'scan', options=('-std=c++17',))
    cap = 1 << 20
    hits_d = cp.zeros(cap, dtype=cp.uint64)
    nh_d = cp.zeros(1, dtype=cp.uint32)
    hits = []
    t0 = time.time()
    start = num(sys.argv[3]) if len(sys.argv) > 3 else 3
    lo = max(3, start | 1)
    while lo <= N:
        count = min(chunk, (N - lo) // 2 + 1)
        nh_d.fill(0)
        threads = 256
        kern(((count + threads - 1) // threads,), (threads,),
             (cp.uint64(lo), cp.uint64(count), hits_d, nh_d, cp.uint32(cap)))
        k = int(nh_d.get()[0])
        assert k <= cap, "hit buffer overflow: raise cap"
        hits.extend(hits_d[:k].get().tolist())
        lo += 2 * count
    cp.cuda.runtime.deviceSynchronize()
    dt = time.time() - t0
    hits.sort()
    print(f"N={N} hits={len(hits)} time={dt:.1f}s first={hits[:8]} last={hits[-3:]}")

    # Independent CPU cross-check: sampled hits must be odd composite Fermat liars, and
    # random odd n near the top of the range must be classified the same way.
    from sympy import isprime
    sample = hits if len(hits) <= 300 else random.Random(1).sample(hits, 300)
    for h in sample:
        assert h % 2 == 1 and not isprime(h) and pow(2, h - 1, h) == 1, h
    hs = set(hits)
    rng = random.Random(2)
    for _ in range(20000):
        x = rng.randrange(max(3, start, N - 10**7), N + 1) | 1
        if x > N:
            continue
        assert (not isprime(x) and pow(2, x - 1, x) == 1) == (x in hs), x
    print("cross-check OK (sympy + Python pow on", len(sample), "hits and 20000 odd n near N)")


if __name__ == '__main__':
    main()
