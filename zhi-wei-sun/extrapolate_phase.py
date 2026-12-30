# Fit the phase of T_1(x) against log log x and extrapolate where Re T_1 next vanishes.
# Run: python extrapolate_phase.py out1e10.txt   (output of ./brute_counts 10000000000 33554432)
import math, numpy as np
MS=[3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
rows=[list(map(float,l.split())) for l in open(__import__('sys').argv[1])]
for m in [3,4,5,6,7,8,10,11,13,17,19,20]:
    k=MS.index(m)
    xs=np.array([r[0] for r in rows]); T=np.array([complex(r[2+3*k],r[3+3*k]) for r in rows]); D=np.array([r[1+3*k] for r in rows])
    ll=np.log(np.log(xs)); ph=np.angle(T)
    # fit phase linear in loglog over last half
    sel=xs>1e8
    a,b=np.polyfit(ll[sel],np.unwrap(ph[sel]),1)
    # predicted loglog where phase hits -pi/2 (Re T1 = 0, next zero going downward)
    cur=np.unwrap(ph)[-1]
    target = -math.pi/2 if cur> -math.pi/2 else -3*math.pi/2
    # nearest zero of cos in direction of motion
    zs=[(math.pi/2 + math.pi*n) for n in range(-6,6)]
    fut=[z for z in zs if (z-cur)/a>0]
    z=min(fut,key=lambda z:(z-cur)/a)
    llz=ll[-1]+(z-cur)/a
    print(f"m={m:2d} D(1e10)={D[-1]:12.1f} ReT1-share={(2/m)*T[-1].real:12.1f} phase={cur:+.3f} slope={a:+.3f} (theory {-math.sin(2*math.pi/m):+.3f}) next ReT1=0 at loglog~{llz:.2f} => log10 x ~ {math.exp(llz)/math.log(10):.1f}")
