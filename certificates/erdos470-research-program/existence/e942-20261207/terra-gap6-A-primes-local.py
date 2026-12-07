from math import gcd,isqrt

def prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S)]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S))
for name,H,S in cases:
    A=104*S;B=105*H
    assert gcd(A,3*157*B)==1
    for ell in (11,13,79,311):
        assert prime(ell) and A%ell==0 and (6*157*B)%ell!=0
        plus=[];minus=[]
        for r in range(ell):
            x=r*(r+6)%ell
            if x==0:continue
            (plus if pow(x,(ell-1)//2,ell)==1 else minus).append(r)
        assert len(plus)==(ell-3)//2 and len(minus)==(ell-1)//2
        target=(-157*pow(B,-1,ell))%ell
        rows=plus if pow(target,(ell-1)//2,ell)==1 else minus
        r=rows[0];t2=target*pow(r*(r+6)%ell,-1,ell)%ell
        t=next(t for t in range(1,ell) if t*t%ell==t2)
        F=A*(t*t+t+1)*(r+1)*(r+7)-B*t*t*r*(r+6)-157
        Ft=A*(2*t+1)*(r+1)*(r+7)-2*B*t*r*(r+6)
        assert F%ell==0 and Ft%ell!=0 and t*r*(r+6)%ell!=0
        print(f'{name} ell={ell} Nplus={len(plus)} Nminus={len(minus)} unit_point_t_r=({t},{r}) dFdt={Ft%ell}')
