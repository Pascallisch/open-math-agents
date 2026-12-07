from math import gcd,isqrt

def is_prime_small(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def pocklington(n, factors):
    F=1
    for p in factors:
        assert is_prime_small(p) and (n-1)%p==0
        F*=p
    assert F>isqrt(n) and pow(2,n-1,n)==1
    assert all(gcd(pow(2,(n-1)//p,n)-1,n)==1 for p in factors)

def mr64(n):
    if n<2:return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True

H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
A=104*S;d=105*H-A;q0=A//d+1
r0=q0+1;r1=q0+3
assert q0==345874484812138 and r0==345874484812139 and r1==345874484812141
pocklington(r0,(88169,1961429101));pocklington(r1,(12251,1388021))
assert 2*88169*1961429101==r0-1
assert 4*9*5*113*12251*1388021==r1-1

def partner(r):
    x=d*r-A;B=A*(r+1);q=B//x+1;delta=x*q-B
    assert x*(d*q-A)==A*(A+d)+d*delta
    return q,delta
q,delta=partner(r0)
assert q==113179338269237549312853586469 and 0<delta<d
assert q==179*632286805973394130239405511
assert gcd(S*(r0+1),105*157)==15 and (q+1)%3==0
print(f'interval_hit r={r0} q={q} delta={delta} q_factor=179 first_sigma_filter=15')
q,delta=partner(r1)
assert q==39133020530404654476993192024 and q%6==0 and delta>d
assert gcd(H*r1,S*(r1+1))==gcd(S*(r1+1),105*157)==1
print(f'admissible_first_r={r1} q={q} delta={delta} q_divisible_by=6')

r=q0;eligible=net=0
for i in range(60):
    r+=1
    while not mr64(r):r+=1
    hr=H*r;sr=S*(r+1)
    if gcd(hr,sr)!=1 or gcd(sr,105*157)!=1:continue
    eligible+=1;q,delta=partner(r)
    if 0<delta<d:net+=1
assert (eligible,net)==(16,0)
print(f'local_probe_prime_bases=60 eligible={eligible} net_hits={net} prime_test=deterministic_64bit_MillerRabin')
