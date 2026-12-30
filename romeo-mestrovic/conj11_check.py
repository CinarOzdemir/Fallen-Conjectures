# usage: python conj11_check.py
# Conjecture 11 checks with exact arithmetic.
#  part 1: S_n(n) == n^3 B_{n-1}/2 (mod n^5)  -- tested for all 2 <= n <= 200 (exact rationals, sympy Bernoulli numbers)
#  part 2: S_{n-1}(n) == n B_{n-1} (mod n^4)  -- tested for 2 <= n <= 200, and at the Wolstenholme prime n = 16843
#          (S computed mod n^4 by modular exponentiation, B_{16842} exactly by sympy).
#  Also: n = 2124679: S_{n-2}(n) mod n^3 (by the hand lemma, part 2 holds at a prime p iff p^3 | S_{p-2}(p) iff p | B_{p-3}).
from sympy import bernoulli, Rational, isprime
import time
def modq(x, M):
    x=Rational(x); from math import gcd
    assert gcd(x.q,M)==1
    return x.p*pow(x.q,-1,M)%M
def Smod(k,n,M): return sum(pow(i,k,M) for i in range(1,n))%M
def B(j): return Rational(-1,2) if j==1 else bernoulli(j)
h1=[];h2=[]
for n in range(2,201):
    if (Smod(n,n,n**5)-modq(Rational(n**3,2)*B(n-1),n**5))%n**5==0: h1.append(n)
    if (Smod(n-1,n,n**4)-modq(n*B(n-1),n**4))%n**4==0: h2.append(n)
print("part 1 holds (so the conjecture fails) for n <= 200:",h1)
print("part 2 holds (so the conjecture fails) for n <= 200:",h2)
p=16843; M=p**4; t=time.time()
s=Smod(p-1,p,M); b=modq(p*bernoulli(p-1),M)
print("n=16843: S_{n-1}(n) mod n^4 =",s,"; n*B_{n-1} mod n^4 =",b,"; equal:",s==b, " (%.1fs)"%(time.time()-t))
print("         difference mod n^5 / n^4 :", ((Smod(p-1,p,p**5)-modq(p*bernoulli(p-1),p**5))%p**5)//p**4)
p=2124679; M=p**3; t=time.time()
print("n=2124679: S_{n-2}(n) mod n^3 =",Smod(p-2,p,M)," (%.1fs)"%(time.time()-t))
