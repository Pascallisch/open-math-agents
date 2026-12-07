from math import gcd,isqrt
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
cases=[('trap',H,S,[(389,[115,274]),(829,[246,583]),(24979,[])]),('square_seed',H*p*p,S*(p*p+p+1),[(53,[23,30]),(1249,[585,664])])]
for name,h,s,fac in cases:
    A=104*s;B=105*h;d=B-A;y=A//d+2;g=d*y-B;K=B*(A-157)
    J=(K+157*d*y)//(g*y**3)+1
    assert g>0 and J<g and J<d and gcd(A,d)==gcd(A-157,d)==1
    lo=y;hi=2*y
    while g*hi**3<=K+157*d*hi:hi*=2
    while lo+1<hi:
        mid=(lo+hi)//2
        if g*mid**3<=K+157*d*mid:lo=mid
        else:hi=mid
    assert lo<d
    print(f'{name} y={y} max_j={J} rmax={lo} gcd_A_d=1 gcd_Aminus157_d=1')
    for ell,roots in fac:
        assert all(ell%i for i in range(2,isqrt(ell)+1)) and d%ell==0
        actual=[z for z in range(ell) if (z*z+1)%ell==0]
        assert actual==roots
        print(f'  ell={ell} forbidden={[-1%ell]+roots} K_mod_ell={(157-A)%ell}')
    if name=='trap':
        r=345874484812237;U=(r+1)*(r*r+1)
        assert gcd(U,d)==1
        j=(157-A)*pow(U,-1,d)%d
        assert j>J
        print(f'  local_e4_control_r={r} unique_modular_j={j} exceeds_bound=True')
