"""Radix-2 NTT over a caller-supplied prime field."""
def transform(values,root,p,inverse=False):
    n=len(values)
    if not n or n&(n-1) or (p-1)%n or pow(root,n,p)!=1 or (n>1 and pow(root,n//2,p)==1): raise ValueError('invalid transform size or root order')
    if inverse: root=pow(root,-1,p)
    def rec(a,w):
        if len(a)==1: return [a[0]%p]
        e=rec(a[::2],w*w%p); o=rec(a[1::2],w*w%p)
        t=[pow(w,i,p)*v%p for i,v in enumerate(o)]
        return [(x+y)%p for x,y in zip(e,t)]+[(x-y)%p for x,y in zip(e,t)]
    out=rec(values,root)
    return [x*pow(n,-1,p)%p for x in out] if inverse else out

def convolution(a,b,root,p,n):
    if not a or not b or n<len(a)+len(b)-1: raise ValueError('insufficient padding')
    x=transform(a+[0]*(n-len(a)),root,p); y=transform(b+[0]*(n-len(b)),root,p)
    return transform([u*v%p for u,v in zip(x,y)],root,p,True)[:len(a)+len(b)-1]
