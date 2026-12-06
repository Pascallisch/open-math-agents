"""Exact comparisons and independent literal interval controls for the bundle repair."""
from fractions import Fraction as F
from math import isqrt,prod

def isprime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def proper(fs):
    ds=[1]
    for q in fs:
        ds=ds+[q*d for d in ds]
    assert len(ds)==len(set(ds))
    return sorted(ds)[:-1]
def literal(ds):
    union=[(0,0)]
    for d in ds:
        new=[]
        for a,b in sorted(union+[(a+d,b+d) for a,b in union]):
            if new and a<=new[-1][1]+1:new[-1]=(new[-1][0],max(b,new[-1][1]))
            else:new.append((a,b))
        union=new
    return union
def fits(fs,g,delta,ps):
    assert all(map(isprime,fs+ps))
    assert len(set(fs+ps))==len(fs+ps)
    K=prod(fs)
    ds=proper(fs)
    s=sum(ds)
    W=s-2*g+1
    A=literal(ds)
    assert any(a<=g and b>=s-g for a,b in A)
    assert max(a1-b0 for (a0,b0),(a1,b1) in zip(A,A[1:]))==delta
    p,u,*rest=ps
    assert delta*p>W and u<=W and p<W
    assert (delta+1)*u<=W+u+p*s
    if not rest:
        assert delta*p-u<=W and delta*p*u<=W+s*(p+u)
    else:
        v,=rest
        assert p>W/2 and v<=W and W+u+v>=delta*p
        assert (delta+1)*v<=W+u+v+p*s
        assert W+s*(p+u+v)>=delta*u*v
        assert W+s*(p+u+v+p*u+p*v+u*v)>=delta*p*u*v
    assert K<F(p*s)
    full=proper(fs+ps)
    C=literal(full)
    cap=sum(full)
    assert any(a<=g and b>=cap-g for a,b in C)
    assert max(a1-b0 for (a0,b0),(a1,b1) in zip(C,C[1:]))==delta
    print('literal control',K,'bundle',ps,'g',g,'gap',delta,'proper total',cap,'interval components',len(C))

gamma=F(499,500)
# Δ2 pair through 19.
y=(21-F(1000,499))/18
assert y>1/gamma
assert F(21,19)+y>2/gamma
assert F(19,21)<gamma
# Δ3 pair and triple through 17.
y=(21-F(1500,499))/16
assert y>1/gamma and 2+y>3/gamma
x=F(1000,499)
z=(21-2*x)/15
assert z>1/gamma and 3*z>3/gamma
c=(21-x)/16
assert 2*c+c*c/x>3/gamma
print('Δ3 triple worst normalized pair cost at m=17:',2*c+c*c/x)
assert (1+F(1,5000))**19<2
V=prod((6143,6911,8191,8747,13121,15551,23327))
for branch,H,delta,m,lo in [('without 5',169184762814837,3,18,61*10**795),
                           ('with 5',55335,2,20,87*10**683)]:
    K=H*V
    result=K*(gamma*K/delta)**m
    assert result>lo
    print(branch,'size exceeds',lo//10**(len(str(lo))-2),'* 10^',len(str(lo))-2)
fits([3,5,7],18,2,[29,31])
fits([3,7,11,13],31,3,[1171,1181,1187])
