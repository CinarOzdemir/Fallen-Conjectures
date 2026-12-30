# Compare exact T_1(x) (from brute_counts output) with the leading term A_1 x (log x)^(w-1).
# Run: python compare_theory.py out.txt   where out.txt = ./brute_counts 100000000 > out.txt
import sys, mpmath as mp
from leading_term import coeff
MS=[3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
rows=[l.split() for l in open(sys.argv[1])]
idx=[int(len(rows)*f)-1 for f in (0.01,0.1,0.5,1.0)]
for m in [3,4,5,7,11,17,19]:
    k=MS.index(m); A,w=coeff(m,1)
    for i in idx:
        r=rows[i]; x=int(r[0]); T=complex(float(r[2+3*k]),float(r[3+3*k]))
        th=complex(A*x*mp.log(x)**(w-1))
        print(m, x, 'T1/th =', T/th)
