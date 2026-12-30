"""small_check.py: direct check of L(x;5,S) = sum_{n<=x} lambda(n;5,S) from the definition, using sympy.factorint,
for x <= 10^5, and the examples quoted in CONJECTURE.md. Independent of the C programs.
lambda(n;5,S) = (-1)^(number of prime factors of n, with multiplicity, that lie in a residue class of S mod 5).
Run: python small_check.py"""
from sympy import factorint
def lam(n,S):
    return (-1)**sum(e for p,e in factorint(n).items() if p%5 in S)
sets={"{1,3}":{1,3},"{2,4}":{2,4},"{3,4}":{3,4},"{1,2}":{1,2},"{2,3}":{2,3},"{1,4}":{1,4}}
N=10**5
for name,S in sets.items():
    L=0; mn=(10**9,0); firstneg=None; vals={}
    for n in range(1,N+1):
        L+=lam(n,S)
        if L<mn[0]: mn=(L,n)
        if L<0 and firstneg is None: firstneg=n
        if n in (10,30,100,1000,10**4,10**5): vals[n]=L
    print(name,"L at 10,30,100,1e3,1e4,1e5:",[vals[k] for k in sorted(vals)],"min",mn,"first negative",firstneg)
for n in (147775661,147775662,147775663):
    print(n,factorint(n),"lambda(n;5,{1,3}) =",lam(n,{1,3}))
print("terms n=1..12 for {1,3}:",[lam(n,{1,3}) for n in range(1,13)])
print("terms n=1..12 for {2,4}:",[lam(n,{2,4}) for n in range(1,13)])
