"""gpu_batch_scan.py: exact integer scan of n = 1..N on the GPU with PyTorch, in chunks.

Pattern: evaluate a vectorised predicate on a whole chunk of n at once (int64 tensors,
so the arithmetic is exact), keep only the hits, move them to the CPU, and
cross-check a sample of them with independent CPU code.

Worked example: count the base-2 Fermat pseudoprimes, i.e. odd composite n with
2^(n-1) = 1 (mod n). Known counts (checked by this script): 245 below 10^6, 750 below 10^7, 2057 below 10^8, 5597 below 10^9.

Run:  python gpu_batch_scan.py N [chunk]      e.g.  python gpu_batch_scan.py 100000000
Needs: PyTorch with CUDA (falls back to the CPU, slowly). No nvcc or CUDA toolkit needed.

Rules for exactness:
- Use int64 only. A product of two residues must stay below 2^63, so keep the modulus
  below 2^31 (that is, n < 2.1e9 here). Past that, split into 32-bit halves or use the CPU.
- Never use float32 for anything you will claim. The FP64 throughput of laptop GPUs is low.
- Adapt `predicate()` and keep the cross-check.
"""
import sys, time, math, random
import torch

dev = 'cuda' if torch.cuda.is_available() else 'cpu'


def powmod_vec(base, exp, mod):
    """base^exp mod mod, elementwise; all int64 tensors, mod < 2^31."""
    result = torch.ones_like(mod)
    b = base % mod
    e = exp.clone()
    while bool((e > 0).any()):
        odd = (e & 1) == 1
        result = torch.where(odd, (result * b) % mod, result)
        b = (b * b) % mod
        e >>= 1
    return result


def prime_mask(limit):
    """Boolean tensor is_prime[0..limit] (simple GPU sieve)."""
    s = torch.ones(limit + 1, dtype=torch.bool, device=dev)
    s[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if s[p]:
            s[p * p::p] = False
    return s


def predicate(n, is_prime_chunk):
    """Example: odd composite n with 2^(n-1) = 1 mod n."""
    odd = (n & 1) == 1
    fermat = powmod_vec(torch.full_like(n, 2), n - 1, n) == 1
    return odd & fermat & ~is_prime_chunk & (n > 1)


def main():
    N = int(float(sys.argv[1]))
    chunk = int(float(sys.argv[2])) if len(sys.argv) > 2 else 1 << 24
    assert N < 2**31, "keep n below 2^31 for exact int64 products"
    t0 = time.time()
    isp = prime_mask(N)
    hits = []
    for lo in range(1, N + 1, chunk):
        hi = min(lo + chunk, N + 1)
        n = torch.arange(lo, hi, dtype=torch.int64, device=dev)
        mask = predicate(n, isp[lo:hi])
        hits.extend(n[mask].tolist())
    if dev == 'cuda':
        torch.cuda.synchronize()
    dt = time.time() - t0
    print(f"device={dev} N={N} hits={len(hits)} time={dt:.1f}s first={hits[:8]}")

    # Independent CPU cross-check on a sample of hits and of non-hits.
    from sympy import isprime
    sample = hits if len(hits) <= 200 else random.Random(1).sample(hits, 200)
    for h in sample:
        assert h % 2 == 1 and not isprime(h) and pow(2, h - 1, h) == 1, h
    hs = set(hits)
    for x in random.Random(2).sample(range(2, N + 1), min(20000, N - 1)):
        expect = x % 2 == 1 and not isprime(x) and pow(2, x - 1, x) == 1
        assert expect == (x in hs), x
    print("cross-check OK (sympy + Python pow on", len(sample), "hits and 20000 random n)")


if __name__ == '__main__':
    main()
