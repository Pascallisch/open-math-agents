"""Independent integer expansion of the coefficients and divisor-row bounds."""
from itertools import product
from math import comb, prod

def multiply(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def excess(t,e):
    a=[-2*len(t),2]; b=[0,2]
    for s,n in zip(t,e):
        p=[1]; g=[1]
        for _ in range(n):
            p=multiply(p,[s,1]); g += [0]
            for j,x in enumerate(p):
                g[j]+=x
        a=multiply(a,g); b=multiply(b,p)
    return list(map(lambda u,v:u-v,a,b))

def coefficients(t,e):
    m=len(e); A=sum(e); v=e.count(1); h=sum(a>=3 for a in e)
    z=2*(-sum(t)-v-comb(m,2))
    w=2*(sum(s*s+(1-2*(a>=2))*s+(a>=3)-(a>=2) for s,a in zip(t,e))+(m-m**3)//3)
    # Away from second cancellation, the C^(A-2) coefficient also
    # includes the C^(A-1) term multiplied by the next coefficient of P.
    return A,z,w+z*sum(s*a for s,a in zip(t,e))

count=0
for m in range(2,7):
    for e in product(range(1,4),repeat=m):
        t=tuple(2*i-8 for i in range(m))
        z=excess(t,e); A,v,w=coefficients(t,e)
        assert (z[A+1],z[A],z[A-1],z[A-2])==(0,0,v,w)
        rows=[0]*(A+1)
        for a in product(*(range(n+1) for n in e)):rows[sum(a)]+=1
        assert rows[A-1]==m and rows[A-2]==m-e.count(1)+comb(m,2)
        if A>=3:
            assert rows[A-3]==sum(a>=3 for a in e)+(m-e.count(1))*(m-1)+comb(m,3)
        count+=1
print(count,'polynomial and row-count checks')

core=9*313*17047**4*2159636974787**2
pairs=[((4,-2), (1,1)),((-8,2),(1,1)),((-12,6),(1,1)),((-12,-6,-2,10),(1,1,1,1)),((-22,-20,-16,14),(1,1,1,1))]
z0,z1,z2,z3,z4=(excess(t,e) for t,e in pairs)
assert z1[:2]==[84,6] and z2[:2]==[308,6]
assert z3[:3]==[4840,-4138,508]; assert z4[:4]==[718200,-54430,-448,68]
for C in range(393,6000):
    E=6*C+308; assert (C-12)*(C+6)>E and 7*(C-12)>E>4*C-10
for C in range(5100,7000):
    E=508*C*C-4138*C+4840
    assert (C-12)*(C-6)*(C-2)>E>0 and 509*(C-12)*(C-6)>E
    assert E>6*83*(C-2)*(C+10)+(2*C-8)*(4*C-9)
assert core>12370336
for C in (12370337,core,1000*core):
    E=68*C**3-448*C**2-54430*C+718200
    t,e=pairs[-1]; p=[C+s for s in t]
    assert prod(p)>E>0
    assert 69*prod(sorted(p)[:3])>E
    assert E>4*13*(C+22)**3 + 2*C*(6*(C+22)**2+4*(C+22)+1)
print('Exact two-form and two four-form witness certificates, arithmetic and exact thresholds checked')
