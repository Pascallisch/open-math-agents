"""Exact rational constants and artificial coefficient controls, not prime claims."""
from fractions import Fraction as R
from math import comb, prod
C=906465
W0=C*393401*393403
assert W0==140289176831443395
assert C*393401**5>10**33
assert R(1693440,C)*R(393401,393400)**4<R(19,10)
assert 2-R(210,W0)>R(19,10)
assert R(105)/(105-R(W0,W0-393))<R(101,100)
assert R(2)/(105-R(104*W0,W0-393))<R(2001,1000)
assert R(105)/(210-R(1000,499))<R(51,100)
assert R(105)/(105-R(1000,499))<R(102,100)
assert (W0+40894)*(R(105,W0)-R(104,W0-393)-R(20,W0**2))>1
assert 105*R(W0,W0+1)+R(20,W0)<105
assert R(101,100)*(R(1,210)+R(381,W0))+92*(R(11,1000*W0)+R(1,W0**2))<R(1,200)
assert R(1998,1000)*R(999,1000)-R(1,100)>R(198,100)
assert R(101,100)*R(21,1000)+R(1,100)<R(999,1000)**2

N=105
a_lo=R(5440**2,N)+5440-784*N-N
a_hi=41160**2+N*392**2+5565+2*41160
assert a_lo>200000
assert a_hi<1730000000
b_abs=R(105**4,4)+N*(41000**3+R(9,2)*41000**2+4*41000+3)
c_abs=R(105**5,5)+N*(41000**4+6*41000**3+8*41000**2+7*41000+2)
assert b_abs<10**16 and c_abs<3*10**20
assert R(8,447)+R(12,200000)+R(84,200000*447)+R(105**4,4*200000**2)+R(200,200000**2)<R(1,50)
assert R(105**5,5*200000**3)+R(48,447*200000)+R(24,200000**2)+R(147,447*200000**2)+R(105,200000**3)<R(1,10000)
assert R(16,100)*200000**3>10**15
assert a_hi**3+40*a_hi*10**16+400*3*10**20<6*10**27
assert (1+R(105,10**6))*R(10**6,10**6-2)**105<2
W=10**33+1
assert R(2*6*10**27,W)<R(1,16000)
assert (R(10**15,20**3)-R(10**39,W))/21>10**9

def mul(u,v):
    return [sum(u[j]*v[i-j] for j in range(i+1)) for i in range(6)]
for k in (1,2,20):
    cs=[2*(i-52)-52 for i in range(N)]
    ex=[3]*N
    if k==1:ex[0]=1
    else:cs[-1]+=k
    co=[1,-105,0,0,0,0]
    for c,j in zip(cs,ex):
        v=[1,0,0,0,0,0]
        for t in range(1,j+1):
            for i in range(t,6):
                v[i]+=(-c)**(i-t)*comb(i-1,i-t)
        co=mul(co,v)
    assert co[:3]==[1,0,-k]
    a,d,e=co[3:]
    K=a**3+2*k*a*d+k*k*e
    assert 10**15<K<6*10**27
    ps=[W+c for c in cs]
    rho=1/(1-R(W-105,W)*prod(sum(R(1,p**t) for t in range(j+1)) for p,j in zip(ps,ex)))
    T=R(W**2,k)+R(a*W,k*k)+R(a*a+k*d,k**3)
    assert R(10**9,W)<rho-T<R(1,16000)
    print("formal shell", k, "a", a, "K", K, "integer distance proof checked")
print("exact rank, center margins, coefficient and cutoff inequalities pass")
