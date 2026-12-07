from math import gcd

def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def val(n,p):
    z=0
    while n%p==0:n//=p;z+=1
    return z

H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S)]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S))
for name,H,S in cases:
    A=104*S;B=105*H
    P=[7*A,8*A,A];T=[-7*A,6*B-8*A,B-A]
    Pminus=P.copy();Pminus[0]-=157
    pp=conv(P,P);v=conv(T,Pminus)
    Delta=[pp[i]+4*v[i] for i in range(5)]
    assert all(z%4==0 for z in Delta)
    f=[z//4 for z in Delta]
    e,d,c,b,a=f
    assert a==A*(4*B-3*A)//4 and val(a,2)==27
    I=12*a*e-3*b*d+c*c
    J=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
    assert (4*I**3-J**2)%27==0
    disc=(4*I**3-J**2)//27
    assert disc%5!=0
    print(f'{name} quartic_ascending={f}')
    print(f'{name} I={I} J={J}')
    print(f'{name} leading_v2={val(a,2)} disc_mod5={disc%5} infinity_rational=False')
