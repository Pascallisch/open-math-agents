"""Independent exact checks of the angular obstruction and Dot's Euler coefficients."""
from itertools import product
from math import comb
from sympy import symbols, expand, factorint, divisor_sigma, isprime

s,v,a,b=symbols('S v a b')
u=3*s+2*v
p,z=u-a,u+a+b
e=s*((p+1)*(u+1)*(z+1)-p*u*z)-p*u*z
j=2*a*(a+b)-5*b*v+b-6*v*v-3*v-3*(b+6*v-3)*s+1
rem=v*(v-1)*(b-2*v+1)
assert expand(e-j*(s+v)-rem)==0
assert expand((j-1).subs({b:-2,v:1})-(2*(a-1)**2-3-3*s))==0
assert expand((j-1).subs({b:0,v:1})-(2*a*a-9*(s+1)))==0
print('Signed angular division and both exceptional equations passed symbolically.')
counts={}
for x in (1,2):
    for y in (1,2):
        for z0 in (1,2):
            n=[x,y,z0].count(2)
            B=(1+x)*(1+y)*(1+z0)-x*y*z0
            assert B%3==(2 if n==2 else 1)
            counts[n]=B%3
print('Residue of the quotient by number of exterior primes 2 modulo 3:',sorted(counts.items()))
seeds=[]
for t in range(1,220,2):
    aa=3*t+1
    sv=6*t*t-1
    uv=3*sv+2
    ps=uv-aa,uv,uv+aa-2
    if all(isprime(p0) for p0 in ps):
        seeds.append((t,ps))
        assert ps[1]+1==3*(sv+1)
print('Formal exceptional prime patterns checked:',len(seeds),'first:',seeds[:2])
# Every choice of heights 2,3,4,5 reconstructs the claimed frozen expansion.
def mul(x,y):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(5)]
for heights in product(range(2,6),repeat=3):
    coef=[1,0,0,0,0]
    for offset,height in zip((0,2,6),heights):
        block=[1,0,0,0,0]
        for power in range(1,min(height,4)+1):
            for k in range(5-power):
                block[power+k]+=(-offset)**k*comb(power+k-1,k)
        coef=mul(coef,block)
    inv=[1]
    for n in range(1,5):
        inv.append(-sum(coef[j]*inv[n-j] for j in range(1,n+1)))
    m=sum(h>=3 for h in heights)
    U=sum(d for d,h in zip((0,2,6),heights) if h>=3)
    V=sum(h>=4 for h in heights)
    assert inv[2:]==[11,-54-m,291+4*m+3*U-V]
print('64 tight-profile coefficient reconstructions through fourth order passed.')
