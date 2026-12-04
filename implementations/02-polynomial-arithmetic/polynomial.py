"""Polynomials in ascending coefficient order over a supplied prime p."""
def trim(a,p):
    a=[x%p for x in a] or [0]
    while len(a)>1 and a[-1]==0: a.pop()
    return a

def add(a,b,p):
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))],p)

def mul(a,b,p):
    if not a or not b: return [0]
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return trim(c,p)

def evaluate(a,x,p):
    v=0
    for c in reversed(a): v=(v*x+c)%p
    return v

def divmod_poly(a,b,p):
    a,b=trim(a,p),trim(b,p)
    if b==[0]: raise ZeroDivisionError('zero polynomial')
    q=[0]*max(1,(len(a)-len(b)+1))
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b); c=a[-1]*pow(b[-1],-1,p)%p; q[k]=c
        a=add(a,[0]*k+[-c*x for x in b],p)
    return trim(q,p),a

def interpolate(xs,ys,p):
    if len(xs)!=len(ys) or not xs or len(set(x%p for x in xs))!=len(xs): raise ValueError('distinct points required')
    result=[0]
    for i,x in enumerate(xs):
        basis=[1]; d=1
        for j,z in enumerate(xs):
            if i!=j: basis=mul(basis,[-z,1],p); d=d*(x-z)%p
        result=add(result,[c*ys[i]*pow(d,-1,p) for c in basis],p)
    return result
