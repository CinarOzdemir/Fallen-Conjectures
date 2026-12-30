# usage: python nonsqfree_check.py QMAX   (needs irregular_pairs_20000.txt in the current folder)
# Non-squarefree case of the Conj 12 criterion: if q^2 | n we need v_q(B_{n-3}) >= 2.
# n-3 = -3 mod q and (n-3) mod (q-1) must be an irregular index kappa of q. By Kummer's congruence mod q^2 the
# condition depends only on j0 = n-3 mod q(q-1). For each irregular q <= QMAX and kappa, test q^3 | S_{j0}(q)
# (equivalent to q^2 | B_{j0} for even j0, (q-1) not dividing j0, q >= 37, by Faulhaber's formula).
import sys
QMAX=int(sys.argv[1])
irr={}
for line in open('irregular_pairs_20000.txt'):
    a=list(map(int,line.split()))
    if len(a)>1: irr[a[0]]=a[1:]
hits=0
for q in sorted(irr):
    if q>QMAX: break
    M=q**3
    for kap in irr[q]:
        # CRT: j = kap mod (q-1), j = -3 mod q
        t=((-3-kap)*pow(q-1,-1,q))%q
        j=kap+(q-1)*t + q*(q-1)   # shift up so j >= q(q-1) > 3
        s=sum(pow(r,j,M) for r in range(1,q))%M
        if s==0: hits+=1; print("class with q^2 | B_{n-3}: q=%d kappa=%d j0=%d"%(q,kap,j%(q*(q-1))),flush=True)
print("done, hits",hits)
