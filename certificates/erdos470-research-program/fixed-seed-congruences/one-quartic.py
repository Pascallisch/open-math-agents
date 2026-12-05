"""Odd exceptional primes for one singleton 43, one fourth power, and remaining squares."""
from pathlib import Path
import runpy
from sympy import sqrt_mod
core=runpy.run_path(str(Path(__file__).with_name('local-decision.py')))
c,exceptional=core['bad_primes'](43,6)
assert c==1
def f(u):return u*u+u+1
for l in exceptional:
    if l==2:continue
    found=False
    for coords in [(),(1,),(1,1),(1,1,1),(1,2),(2,)]:
        P,V=43,44
        for u in coords:P*=u*u;V*=f(u)
        for x in range(1,l):
            A=(V*f(x)-2*P*x*x)%l;B=V*f(x)%l;C=(V*f(x)-6)%l
            if A==0:
                ys=[-C*pow(B,-1,l)%l] if B else []
            else:
                ys=[(int(z)-B)*pow(2*A,-1,l)%l for z in sqrt_mod((B*B-4*A*C)%l,l,all_roots=True)]
            for y in ys:
                if y and (2*A*y+B)%l:
                    assert (A*y*y+B*y+C)%l==0
                    print(l,coords+(x,y),(2*A*y+B)%l);found=True;break
            if found:break
        if found:break
    assert found
for b in range(3,16):
    m=2**b
    target=23*pow(55,-1,m)%m
    assert target in {pow(9,j,m) for j in range(m//8)}
print('binary ratio 23/55 is one mod eight')
