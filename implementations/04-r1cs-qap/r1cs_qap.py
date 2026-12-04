"""R1CS and QAP using the polynomial module; prime p is a precondition."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'02-polynomial-arithmetic'))
from polynomial import add,mul,interpolate,divmod_poly

def validate_shape(A,B,C,w,p):
    if not w or w[0]!=1 or not A or not len(A)==len(B)==len(C) or len(A)>=p or any(len(row)!=len(w) for M in (A,B,C) for row in M): raise ValueError('invalid R1CS shape or constant wire')

def satisfied(A,B,C,w,p):
    validate_shape(A,B,C,w,p)
    dot=lambda row: sum(x*y for x,y in zip(row,w))%p
    return all(dot(a)*dot(b)%p==dot(c) for a,b,c in zip(A,B,C))

def qap(A,B,C,w,p):
    validate_shape(A,B,C,w,p)
    xs=list(range(1,len(A)+1))
    columns=[[interpolate(xs,list(col),p) for col in zip(*M)] for M in (A,B,C)]
    combined=[]
    for M in columns:
        s=[0]
        for poly,v in zip(M,w): s=add(s,[v*c for c in poly],p)
        combined.append(s)
    a,b,c=combined; t=[1]
    for x in xs: t=mul(t,[-x,1],p)
    h,r=divmod_poly(add(mul(a,b,p),[-v for v in c],p),t,p)
    return columns,t,h,r
