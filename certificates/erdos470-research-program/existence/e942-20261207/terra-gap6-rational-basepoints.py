from math import gcd

def valuation(n,p):
    assert n
    k=0
    while n%p==0:n//=p;k+=1
    return k

def roots_2power(u,k):
    assert u%8==1 and k>=3
    roots=[1,3,5,7]
    for j in range(3,k):
        mod=1<<(j+1)
        roots=[v for r in roots for v in (r,r+(1<<j)) if (v*v-u)%mod==0]
    return roots

H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S)]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S))
for name,H,S in cases:
    A=104*S;B=105*H;d=B-A;h=6
    assert valuation(A,2)==27 and H%8==1 and pow(H%13,6,13)==12
    assert valuation(B,3)==1 and A%3==1 and d%3!=0
    assert valuation(d*d*h*h+4*A*B,3)==1
    assert valuation(4*157*B*(h-1),3)==1
    assert (d*d*h*h+4*A*B-628*d)%5==3
    aa=3*A-B;bb=3*A*(h+2)-B*h;cc=3*A*(h+1)-157
    assert valuation(bb*bb-4*aa*cc,3)==1
    allowed=[]
    for r in range(1,13):
        if (r+h)%13==0:continue
        z=(-pow((H*r*(r+h))%13,-1,13))%13
        if pow(z,6,13)==1:allowed.append(r)
    assert allowed==[1,6,8,9,11,12]
    mod=1<<27
    for r in (31,271,451,691):
        u=(-157*pow((B*r*(r+h))%mod,-1,mod))%mod
        assert len(roots_2power(u,27))==4
    print(f'{name} v2_A=27 H_mod8=1 H_legendre13=-1 Tzero_disc_v3=1 tminus1_disc_mod5=3 tplus1_disc_v3=1')
    print(f'  r_mod13_allowed={allowed} r_mod840=[31,271,451,691] four_square_roots_mod_2^27=True')
    points=[(3,2,1),(5,1,1),(7,6,3),(13,4 if name=='trap' else 2,1)]
    for ell,t,r in points:
        F=A*(t*t+t+1)*(r+1)*(r+7)-B*t*t*r*(r+6)-157
        Ft=A*(2*t+1)*(r+1)*(r+7)-2*B*t*r*(r+6)
        Fr=A*(t*t+t+1)*(2*r+8)-B*t*t*(2*r+6)
        assert F%ell==0 and (Ft%ell or Fr%ell) and t*r*(r+6)%ell
        print(f'  p={ell} point_t_r=({t},{r}) derivative_t_r=({Ft%ell},{Fr%ell}) nonsingular=True')
