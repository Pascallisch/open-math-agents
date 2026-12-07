from math import gcd,isqrt

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def coeffs(A,B):
    P=[7*A,8*A,A];T=[-7*A,6*B-8*A,B-A]
    pm=P.copy();pm[0]-=157
    u=conv(P,P);v=conv(T,pm)
    return [u[i]+4*v[i] for i in range(5)]

H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S)]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S))
for name,h,s in cases:
    A=104*s;B=105*h;d=B-A;hgap=6
    assert A%105==79 and d>0
    q0=A//d+1;f2=lambda z:d*z*z-A*(z+1)
    assert f2(q0)<0
    y=q0+1;g=d*y-B;assert g>0
    T=lambda r:d*r*(r+hgap)-A*(2*r+hgap+1)
    lo=0;hi=1
    while T(hi)<=0:hi*=2
    while lo+1<hi:
        m=(lo+hi)//2
        if T(m)>0:hi=m
        else:lo=m
    rmin=hi
    F=lambda r:g*r*(r+hgap)-A*y*(2*r+hgap+1)
    lo=rmin;hi=2*lo
    assert F(lo)<0
    while F(hi)<0:hi*=2
    while lo+1<hi:
        m=(lo+hi)//2
        if F(m)<0:lo=m
        else:hi=m
    assert [v%5 for v in coeffs(A,B)]==[2,0,3,2,2]
    # 2(z+1)(z+2)(z²−2z−2) modulo 5 is squarefree:
    assert all((z*z-2*z-2)%5 for z in range(5))
    print(f'{name} A_mod105={A%105} t_min={y} r_min={rmin} r_max={lo} discrim_mod5=[2,0,3,2,2] squarefree=True')
allowed=[]
for t in range(105):
    for r in range(105):
        if gcd(t*r*(r+6),105)!=1:continue
        if (79*(t*t+t+1)*(r+1)*(r+7)-157)%105==0:allowed.append((t,r))
assert allowed==[(38,61),(41,31),(83,31),(101,61)]
print('allowed_mod105_t_r',allowed)
# True-output local control; no equality claimed.
H,S=cases[0][1:];t,r=1091,1291
assert all(trial(v) for v in (t,r,r+6))
Q=H*t*t*r*(r+6);sig=S*(t*t+t+1)*(r+1)*(r+7)
F0=104*sig-105*Q-157
assert gcd(Q,sig)==gcd(sig,105*157)==1 and F0>0 and F0%105==0
print(f'local_control_t={t} r={r} s={r+6} F={F0} E={942+6*F0} gcds=1,1')
