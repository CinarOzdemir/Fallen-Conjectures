# usage: python large_prime_search.py PMAX MMAX   (needs irregular_pairs_20000.txt in the current folder)
# Conj 12 family search with one large prime: n = p*m, p > m prime, p | numerator(B_{m-3}) (Kummer: then p | B_{n-3}),
# and for each prime q | m (squarefree m): (q, (n-3) mod (q-1)) irregular pair.  Primes p up to PMAX found by gcd with a prime product.
import sys, math
from sympy import bernoulli, primerange, factorint
PMAX=int(sys.argv[1]); MMAX=int(sys.argv[2])
irr={}
for line in open('irregular_pairs_20000.txt'):
    a=list(map(int,line.split()))
    if len(a)>1: irr[a[0]]=set(a[1:])
def prod_tree(lst):
    while len(lst)>1:
        lst=[lst[i]*lst[i+1] if i+1<len(lst) else lst[i] for i in range(0,len(lst),2)]
    return lst[0]
P=prod_tree(list(primerange(3,PMAX)))
print("prime product bits",P.bit_length(),flush=True)
ip=sorted(irr)
# candidate m: squarefree products of irregular primes, m <= MMAX
ms=[]
def dfs(start,cur,fac):
    if cur>1: ms.append((cur,fac))
    for i in range(start,len(ip)):
        if cur*ip[i]>MMAX: break
        dfs(i+1,cur*ip[i],fac+[ip[i]])
dfs(0,1,[])
print(len(ms),"values of m",flush=True)
for idx,(m,fac) in enumerate(sorted(ms)):
    if idx%100==0: print('progress m =',m,flush=True)
    N=bernoulli(m-3).p
    g=math.gcd(P%abs(N),abs(N))
    if g==1: continue
    for p in factorint(g):
        if p<=m: continue
        n=p*m
        if all(((n-3)%(q-1)) in irr[q] for q in fac):
            print("HIT n=%d = %d * %s"%(n,p,"*".join(map(str,fac))),flush=True)
print("done: all",len(ms),"values of m <=",MMAX,"checked with primes p <",PMAX)
