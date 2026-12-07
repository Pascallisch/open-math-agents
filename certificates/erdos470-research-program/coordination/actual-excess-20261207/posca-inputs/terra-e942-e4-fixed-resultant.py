from math import gcd,isqrt
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
cases=[('trap',H,S),('square_seed',H*p*p,S*(p*p+p+1))]
N=100000;sieve=bytearray(b'\x01')*(N+1);sieve[:2]=b'\0\0'
for v in range(2,isqrt(N)+1):
    if sieve[v]:
        for z in range(v*v,N+1,v):sieve[z]=0
for name,h,s in cases:
    A=104*s;B=105*h;d=B-A;y=A//d+2;g=d*y-B
    K=B*(A-157);T=157*d
    L=K**4+157*A*(K-T)*(K*K+T*T)
    assert gcd(d,K)==1 and gcd(L,157*A*B*d)==1 and g>0 and K>T
    for r in (y,y+1,y+8):
        x=d*r**4-A*sum(r**j for j in range(4));W=K+T*r
        assert (T**4*x-d*L)%W==0
        assert x>g*r**3
    lo=y;hi=2*y
    while g*hi**3<=K+T*hi:hi*=2
    while lo+1<hi:
        mid=(lo+hi)//2
        if g*mid**3<=K+T*mid:lo=mid
        else:hi=mid
    xmin=g*y**3;xmax=K+T*lo
    factors=[v for v in range(2,N+1) if sieve[v] and L%v==0]
    assert factors==([1187] if name=='trap' else [])
    print(f'{name} L={L}')
    print(f'  digits={len(str(L))} gcd_L_157ABd=1 small_prime_factors={factors}')
    print(f'  rmin={y} rmax={lo} x_lower_exclusive={xmin} x_upper_inclusive={xmax}')
