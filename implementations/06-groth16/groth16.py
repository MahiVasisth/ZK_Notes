"""Educational Groth16 for a fixed circuit, BN254. Never use in production."""
from secrets import randbelow
from py_ecc.optimized_bn128 import G1,G2,Z1,Z2,add,multiply,neg,pairing,curve_order as P,is_on_curve,b,b2,is_inf
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'04-r1cs-qap'))
from r1cs_qap import qap,satisfied
from polynomial import evaluate

def scalar(): return randbelow(P-1)+1

def msm(points,values,zero):
    if len(points)!=len(values): raise ValueError('length mismatch')
    for point,value in zip(points,values): zero=add(zero,multiply(point,value%P))
    return zero

def setup(A,B,C,public_count):
    n=len(A[0]); m=len(A)
    if not 0<=public_count<n: raise ValueError('invalid public count')
    cols,t,_,_=qap(A,B,C,[1]+[0]*(n-1),P)
    alpha,beta,gamma,delta= [scalar() for _ in range(4)]
    tau=scalar()
    while evaluate(t,tau,P)==0: tau=scalar()
    u,v,w=[[evaluate(poly,tau,P) for poly in M] for M in cols]
    k=[(beta*x+alpha*y+z)%P for x,y,z in zip(u,v,w)]
    cut=public_count+1
    pk=dict(A=A,B=B,C=C,cut=cut,alpha=multiply(G1,alpha),beta1=multiply(G1,beta),beta2=multiply(G2,beta),delta1=multiply(G1,delta),delta2=multiply(G2,delta),u=[multiply(G1,x) for x in u],v1=[multiply(G1,x) for x in v],v2=[multiply(G2,x) for x in v],private=[multiply(G1,x*pow(delta,-1,P)%P) for x in k[cut:]],h=[multiply(G1,pow(tau,i,P)*evaluate(t,tau,P)*pow(delta,-1,P)%P) for i in range(m-1)])
    vk=dict(alpha=pk['alpha'],beta=pk['beta2'],gamma=multiply(G2,gamma),delta=pk['delta2'],public=[multiply(G1,x*pow(gamma,-1,P)%P) for x in k[:cut]])
    return pk,vk

def prove(pk,w):
    if not satisfied(pk['A'],pk['B'],pk['C'],w,P): raise ValueError('invalid witness')
    _,_,h,remainder=qap(pk['A'],pk['B'],pk['C'],w,P)
    if remainder!=[0]: raise ValueError('nonzero remainder')
    r,s=scalar(),scalar()
    a=add(add(pk['alpha'],msm(pk['u'],w,Z1)),multiply(pk['delta1'],r))
    b1=add(add(pk['beta1'],msm(pk['v1'],w,Z1)),multiply(pk['delta1'],s))
    bproof=add(add(pk['beta2'],msm(pk['v2'],w,Z2)),multiply(pk['delta2'],s))
    h=h if h!=[0] else []
    if len(h)>len(pk['h']): raise ValueError('quotient degree')
    c=add(msm(pk['private'],w[pk['cut']:],Z1),msm(pk['h'][:len(h)],h,Z1))
    c=add(add(c,multiply(a,s)),add(multiply(b1,r),neg(multiply(pk['delta1'],r*s%P))))
    return a,bproof,c

def verify(vk,public,proof):
    if len(public)+1!=len(vk['public']) or any(type(x)!=int or not 0<=x<P for x in public): return False
    try:
        a,bproof,c=proof
        for point,curve in ((a,b),(bproof,b2),(c,b)):
            if not is_on_curve(point,curve) or not is_inf(multiply(point,P)): return False
        acc=msm(vk['public'],[1]+list(public),Z1)
        return pairing(bproof,a)==pairing(vk['beta'],vk['alpha'])*pairing(vk['gamma'],acc)*pairing(vk['delta'],c)
    except (TypeError,ValueError,IndexError,AttributeError,AssertionError): return False
