"""Check actual D=6 primitive-abundance controls including semiperfect certificates."""
from math import prod
from itertools import product
C=315;ps=[311,313,317]
core=[(3,2),(5,1),(7,1)]
patterns=[(2,2,2),(1,2,2),(2,1,2),(2,2,1)]
def divs(fac):
    return sorted(prod(a) for a in product(*[[p**j for j in range(e+1)] for p,e in fac]))
def merge(A):
    out=[]
    for x,y in sorted(A):
        if out and x<=out[-1][1]+1:out[-1]=(out[-1][0],max(y,out[-1][1]))
        else:out.append((x,y))
    return out
def represent(ds,target):
    u=[(0,0)];stack=[]
    for d in ds:
        if d>target:break
        stack.append((d,u))
        u=merge(u+[(x+d,min(target,y+d)) for x,y in u if x+d<=target])
        if u[-1][1]<target:continue
        certificate=[]
        residual=target
        for d,old in reversed(stack):
            if not any(a<=residual<=b for a,b in old):
                residual-=d;certificate.append(d)
                assert any(a<=residual<=b for a,b in old)
        assert residual==0
        return certificate
    raise AssertionError('No omission representation found')
for ex in patterns:
    f=core+list(zip(ps,ex))
    ds=divs(f);n=ds.pop();e=sum(ds)-n
    assert e>0
    deficient=[]
    for i,(p,a) in enumerate(f):
        smaller=f[:];smaller[i]=(p,a-1)
        deficient.append(sum(divs(smaller))<2*(n//p))
    assert all(deficient)==(ex!=(2,2,2))
    r=represent(ds,e)
    assert sum(r)==e and len(r)==len(set(r)) and set(r)<=set(ds) and sum(set(ds)-set(r))==n
    print(ex,'N',n,'E',e,'omission list',sorted(r))
