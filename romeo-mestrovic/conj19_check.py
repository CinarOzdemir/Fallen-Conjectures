# Check of Conjecture 19 (side check): sum_{i=0}^k (1+n(k+1-i)) C(2k+2,2i) S_{2i}(n) == -1 (mod n^3) for even n <= 200, 1 <= k < 40.
# usage: python conj19_check.py   (prints the number of failures and the first few)
from math import comb
def pows(n,K):
    # S[j] = sum_{i<n} i^j for j<=K
    S=[0]*(K+1)
    for i in range(1,n):
        t=1
        for j in range(K+1):
            S[j]+=t; t*=i
    return S
bad=[]
for n in range(2,201,2):
    M=n**3
    S=[s%M for s in pows(n,2*40)]
    for k in range(1,40):
        v=sum((1+n*(k+1-i))*comb(2*k+2,2*i)*S[2*i] for i in range(k+1))
        if (v+1)%M: bad.append((n,k,(v+1)%M))
print(len(bad), bad[:20])
