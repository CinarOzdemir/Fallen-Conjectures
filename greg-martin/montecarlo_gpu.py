"""montecarlo_gpu.py: independent Monte Carlo check (PyTorch, GPU) of 1 - delta = P(B + X <= 0), where
X = sum_gamma 2|c_gamma| cos(theta_gamma) + N(0, Vtail), theta_gamma iid uniform on [0, 2pi) (the GRH+LI model).
Run: python montecarlo_gpu.py coef.json Vtail nbatches [batch]"""
import sys, json, torch, math
D=json.load(open(sys.argv[1])); Vt=float(sys.argv[2]); nb=int(sys.argv[3]); bs=int(sys.argv[4]) if len(sys.argv)>4 else 400000
dev='cuda'; a=torch.tensor(D['absc'],dtype=torch.float32,device=dev)*2; B=D['B']
g=torch.Generator(device=dev); g.manual_seed(12345)
hits=0; tot=0
for i in range(nb):
    th=torch.rand(bs,a.numel(),generator=g,device=dev)*(2*math.pi)
    X=(torch.cos(th)*a).sum(1)+torch.randn(bs,generator=g,device=dev)*math.sqrt(Vt)
    hits+=int((X<=-B).sum()); tot+=bs
p=hits/tot; print("samples",tot,"hits",hits,"1-delta =",p,"+-",math.sqrt(p*(1-p)/tot))
