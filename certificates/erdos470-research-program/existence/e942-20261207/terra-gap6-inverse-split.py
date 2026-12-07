from math import gcd,isqrt
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S)]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S))

def proj(A,B,ell):
    allowed=set()
    for t in range(1,ell):
        St=A*(t*t+t+1);dt=B*t*t-St
        for x in range(ell):
            r=(x-3)%ell;s=(x+3)%ell
            if r==0 or s==0:continue
            if ell in (3,5,7) and ((t*t+t+1)*(r+1)*(s+1))%ell==0:continue
            if (dt*x*x-2*St*x-9*dt-St+157)%ell==0:
                assert ((dt*x-St)**2-(St*St+dt*(9*dt+St-157)))%ell==0
                allowed.add(t)
    return allowed

def count_res(lo,hi,res,mod):
    return sum((hi-z)//mod-(lo-1-z)//mod for z in res)

rr=[z for z in range(10920) if z%840 in (31,271,451,691) and z%13 in (1,6,8,9,11,12)]
assert len(rr)==24
for name,h,sig in cases:
    A=104*sig;B=105*h;d=B-A;y=A//d+2;c=(6*A+d-1)//d
    assert d>0 and A%105==79 and gcd(A,d)==1
    q0=y-1;f2=lambda t:d*t*t-A*(t+1)
    assert f2(q0)<0 and f2(y)>0
    P=A*(c+1)*(c+7);K=B*c*(c+6)
    assert K>P
    f=lambda t:P*(t*t+t+1)-K*t*t
    lo=0;hi=1
    while f(hi)>0:hi*=2
    while lo+1<hi:
        mid=(lo+hi)//2
        if f(mid)>0:lo=mid
        else:hi=mid
    tmax=lo
    assert f(tmax)>0 and f(tmax+1)<=0 and tmax>=y
    Tr=lambda r:d*r*(r+6)-A*(2*r+7)
    lo=0;hi=1
    while Tr(hi)<=0:hi*=2
    while lo+1<hi:
        mid=(lo+hi)//2
        if Tr(mid)>0:hi=mid
        else:lo=mid
    rmin=hi
    assert rmin<c
    p11=proj(A,B,11);p13=proj(A,B,13);p17=proj(A,B,17)
    tt=[z for z in range(30030) if z%210 in (41,83,101,143) and z%11 in p11 and z%13 in p13]
    assert len(tt)==144
    print(f'{name} c={c} rmin={rmin} direct_raw={c-rmin} direct_mod10920={count_res(rmin,c-1,rr,10920)}')
    print(f'{name} tmin={y} tmax={tmax} inverse_raw={tmax-y+1} inverse_mod30030={count_res(y,tmax,tt,30030)}')
    print(f'{name} t_projection_mod11={sorted(p11)} mod13={sorted(p13)} mod17_count={len(p17)}')
    for ell in (2,3,5,7,11,13,17,19,23,29,31,37,41,43):
        allowed=proj(A,B,ell)
        assert allowed
    print(f'{name} first_14_prime_projections_nonempty=True no_interval_sweep=True')
