# saddle-point (Lugannani-Rice) estimate of P(X <= -B), X = sum 2|c| cos(theta) + N(0, Vtail)
# K(l) = sum log I0(2|c| l) + Vtail l^2/2 (cumulant generating function of X), symmetric.
import json, sys, numpy as np
from scipy.special import i0e, i1e
from scipy.optimize import brentq
from scipy.stats import norm
def run(a,B,Vt):
    # P(X <= -B) = P(X >= B) by symmetry
    K=lambda l: np.sum(np.log(i0e(2*a*l))+2*a*l)+Vt*l*l/2
    def K1(l):
        r=i1e(2*a*l)/i0e(2*a*l); return np.sum(2*a*r)+Vt*l
    def K2(l):
        z=2*a*l; r=i1e(z)/i0e(z); dr=np.where(z>1e-8,1-r/np.where(z>1e-8,z,1)-r*r,0.5)
        return np.sum(4*a*a*dr)+Vt
    l=brentq(lambda l: K1(l)-B,1e-9,1e4)
    w=np.sign(l)*np.sqrt(2*(l*B-K(l))); u=l*np.sqrt(K2(l))
    return norm.sf(w)+norm.pdf(w)*(1/u-1/w), l
if __name__=="__main__":
    d=int(sys.argv[1]); D=json.load(open(sys.argv[2])); a=np.array(D['absc']); B=D['B']; Vt=float(sys.argv[3])
    p,l=run(a,B,Vt); print("d=",d,"B=",B,"zeros",len(a),"Vtail",Vt,"saddle l=",l,"1-delta (Lugannani-Rice) =",p)
