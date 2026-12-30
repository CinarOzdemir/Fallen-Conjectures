# usage: python verify_decomp.py n 12   (n squarefree; checks p^3 | S_{n-2}(n) for each prime p | n; "15" uses k=(n-1)/2)
# Verify v_p(S_k(n)) for k given, using binomial decomposition n = p*m:
#  S_k(n) = sum_{j<m} sum_{r<p} (jp+r)^k == m*S_k(p) + k*p*S_{k-1}(p)*sum j + C(k,2)*p^2*S_{k-2}(p)*sum j^2  (mod p^3)
# where S_t(p) = sum_{r=1}^{p-1} r^t computed mod p^3 by modular exponentiation (r=0 term is 0 for t>=1).
import sys
from sympy import factorint
def S_mod_p3(k,n,p):
    M=p**3; m=n//p
    St=lambda t: sum(pow(r,t,M) for r in range(1,p))%M
    s1=m*(m-1)//2; s2=(m-1)*m*(2*m-1)//6
    return (m*St(k) + k*p*St(k-1)*s1 + (k*(k-1)//2)*p*p*St(k-2)*s2)%M
n=int(sys.argv[1]); kind=sys.argv[2]
k = n-2 if kind=='12' else (n-1)//2
for p,a in factorint(n).items():
    assert a==1
    r=S_mod_p3(k,n,p)
    print(p, "S mod p^3 =", r, "divisible" if r==0 else "NOT divisible")
