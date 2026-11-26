"""Truncated integer series check; the proof itself is formal."""
def add(*ps):
    out={}
    for p in ps:
        for i,a in p.items():
            out[i]=out.get(i,0)+a
    return {i:a for i,a in out.items() if a}

def mul(p,q,D):
    out={}
    for i,a in p.items():
        for j,b in q.items():
            if i+j<=D:
                out[i+j]=out.get(i+j,0)+a*b
    return {i:a for i,a in out.items() if a}

def power(p,k,D):
    v={0:1}
    while k:
        if k%2:
            v=mul(v,p,D)
        p=mul(p,p,D)
        k//=2
    return v

def compose(p,q,D):
    acc={}
    for i,a in p.items():
        acc=add(acc,{j:a*v for j,v in power(q,i,D).items()})
    return acc

for b in range(2,6):
    h=b*b-1
    D=b+7*h+1
    x={1:1}
    f={}
    for _ in range(D+1):
        nxt=power(add(x,compose(f,f,D)),b,D)
        if nxt==f: break
        f=nxt
    else:
        raise AssertionError("fixed point did not stabilize")
    H={}
    for e,a in f.items():
        assert e%h==b%h
        if e+1<=D:
            q,r=divmod((b+1)*a,e+1)
            assert r==0
            H[e+1]=q
    ff=mul(f,compose(f,f,D),D)
    assert H==add(mul(x,f,D),{i:-b*a for i,a in ff.items()},compose(H,f,D))
    print("b =",b,"; first 8 normalized coefficients:",[H[b+1+j*h] for j in range(8)])
