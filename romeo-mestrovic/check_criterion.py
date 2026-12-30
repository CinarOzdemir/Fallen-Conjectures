# usage: python check_criterion.py   (exact sympy arithmetic, all odd n < 700; prints mismatches with Lemma 1)
# test: for odd n, p|n, p>=5, p^a||n : v_p(S_{n-2}(n)) = 2a + v_p(B_{n-3}) whenever that is < 3a
from sympy import bernoulli, factorint, Rational
def vp(x,p):
    x=Rational(x)
    if x==0: return 99
    v=0; a,b=x.p,x.q
    while a%p==0: a//=p; v+=1
    while b%p==0: b//=p; v-=1
    return v
bad=0; tested=0
for n in range(5,700,2):
    S=sum(pow(i,n-2) for i in range(1,n))
    B=bernoulli(n-3)
    for p,a in factorint(n).items():
        if p<5: continue
        pred=2*a+vp(B,p); act=vp(S,p)
        tested+=1
        if pred<3*a and pred!=act: bad+=1; print("mismatch",n,p,a,pred,act)
        if pred>=3*a and act<3*a: bad+=1; print("mismatch2",n,p,a,pred,act)
print("tested",tested,"bad",bad)
