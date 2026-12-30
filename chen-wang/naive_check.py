# naive_check.py -- independent check of the counterexamples, from the raw definition.
# Expands prod (1 - q^j) over 1<=j<=K*n, K not dividing j, by in-place updates c[i] -= c[i-j]
# with plain Python integers (no flint, no product tree), d times; prints all coefficients near the
# counterexamples.  Usage: python naive_check.py
def expand(K, n, d=1):
    D = d*K*(K-1)//2*n*n
    c = [1] + [0]*D
    for _ in range(d):
        for j in range(1, K*n+1):
            if j % K:
                for i in range(D, j-1, -1):
                    c[i] -= c[i-j]
    return c
for n in (2, 3):
    c = expand(7, n)
    print(f"(q;q)_{7*n}/(q^7;q^7)_{n}: degree {len(c)-1}, palindromic {c == c[::-1]}")
    print("  violations of (11.9):", [(i, i % 7, c[i]) for i in range(len(c)) if (i % 7 == 0 and c[i] < 0) or (i % 7 in (1, 3, 4, 6) and c[i] > 0)])
c = expand(7, 2); print("  n=2, exponents 35..49 (exp, exp mod 7, coeff):", [(i, i % 7, c[i]) for i in range(35, 50)])
c = expand(7, 3); print("  n=3, exponents 49..63:", [(i, i % 7, c[i]) for i in range(49, 64)])
c = expand(4, 3)
print(f"(q;q)_12/(q^4;q^4)_3: degree {len(c)-1}, c_m = -c_(54-m): {all(c[i] == -c[54-i] for i in range(55))}")
print("  c_{4m+1}, m=0..13:", [(4*m+1, c[4*m+1]) for m in range(14)])
print("  stated range for c_{4m+1}<=0 (n=3 odd, d=1): m <= (54-8+2)/8 =", (54-8+2)/8)
c = expand(4, 5)
print("(q;q)_20/(q^4;q^4)_5: c_71 =", c[71], " c_79 =", c[79], "(the paper's listed exceptions)")
