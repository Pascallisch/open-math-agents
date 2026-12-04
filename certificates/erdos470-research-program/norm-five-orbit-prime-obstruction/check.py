"""Check the quadratic-character obstructions and ten independent prime-order extensions."""
import json
from math import gcd, prod
from pathlib import Path
import sys

from sympy import isprime, sqrt_mod

sys.set_int_max_str_digits(0)
here = Path(__file__).resolve().parent
data = here if (here / 'menu.json').exists() else here.parent / 'existence'
prior = here if (here / 'moved-index.gp').exists() else here.parent / 'fiftythird'
menu_path = here / 'menu.json' if data == here else data / 'quartic48-seed-tenth-menu-100000000.json'
menu = json.loads(menu_path.read_text())['rows']
u = 21339984
t = u*u - 5
assert isprime(t) and t == 455394917120251

def character(a, q):
    x = pow(a % q, (q - 1) // 2, q)
    return -1 if x == q-1 else x

def powers(a, b, n, m):
    # M(x,y) has rows (x,t*y), (y,x). Its powers act on all Pell points.
    x, y = 1, 0
    while n:
        if n & 1:
            x, y = (a*x + t*b*y) % m, (b*x + a*y) % m
        a, b = (a*a + t*b*b) % m, 2*a*b % m
        n //= 2
    return x, y

def read_integer(f):
    size = int.from_bytes(f.read(4), 'big', signed=True)
    assert size > 0
    block = f.read(size)
    assert len(block) == size
    return int.from_bytes(block, 'big')

def root_data(q):
    roots = [(2+int(s))*pow(3,-1,q) % q for s in sqrt_mod(22,q,all_roots=True)]
    h = [int(a) for a in sqrt_mod(5,q,all_roots=True)]
    assert len(roots) == len(h) == 2
    assert all((3*x*x-4*x-6) % q == 0 and character((x*x-5)*t,q)==1 for x in roots)
    signs = {character((u+b)*(x+b),q) for x in roots for b in h}
    assert len(signs) == 1 and 0 not in signs and character(2*t,q)==1
    return roots, signs.pop()

def unit(m):
    d, f = half_d % m, half_f % m
    assert (d*d-t*f*f+2) % m == 0
    return (d*d+1) % m, (d*f) % m

def member(m, n, subgroup_order, X, Y):
    # Compare a target with the orbit start using its conjugate divided by norm 5.
    a,b = unit(m)
    v,w = powers(a,b,n,m)
    x,y = (u*v+t*w) % m, (v+u*w) % m
    inv5 = pow(5,-1,m)
    dx,dy = (X*x - t*Y*y)*inv5 % m, (Y*x - X*y)*inv5 % m
    assert (dx*dx-t*dy*dy) % m == 1
    return powers(dx,dy,subgroup_order,m) == (1,0)

with open(sys.argv[1], 'rb') as f:
    half_d,half_f = read_integer(f),read_integer(f)
    assert f.read(1) == b''
n0,D = map(int,(prior/'moved-index.gp').read_text().split())
Q = (1709**19-1)//1708
S0 = (t+1)*prod(p*p+p+1 for p in [19,13499,26171,44171,52571,67931,75731])*Q
used = D*(Q+1)*200003170012561
negative, accepted = [], []
joint = S0
for p,r,q,s in menu:
    assert p==2*r+1 and q==p*p+p+1==2*s-1 and all(isprime(v) for v in (p,r,q,s))
    assert character(t,p)==1 and character(t,q)==-1 and q%8==5
    roots, sign = root_data(q)
    if sign < 0:
        negative.append(p)
        continue
    a,b=unit(p*p)
    assert powers(a,b,2*p*r,p*p)==(1,0)
    assert all(powers(a,b,k,p*p)!=(1,0) for k in (2*p,2*r))
    assert len([x for x in sqrt_mod(5,p*p,all_roots=True) if member(p*p,n0%(2*p*r),p*r,int(x),p)])==1
    a,b=unit(q)
    assert (a,b)!=(1,0) and powers(a,b,s,q)==(1,0)
    count=0
    for x in roots:
        for y in sqrt_mod((x*x-5)*pow(t,-1,q),q,all_roots=True):
            count+=member(q,n0%(2*s),s,x,int(y))
    assert count==4
    period=p*r*s
    assert min(p,r,s)>10000001 and gcd(period,used)==gcd(q,joint)==1
    used*=period
    joint*=q
    accepted.append(p)
print('rejected for every index:',negative)
print('accepted signed extensions:',accepted)
print('joint Euler product:',joint)
assert len(negative)==15 and len(accepted)==10 and len(str(joint))==286

for q in (61,109):
    roots,sign=root_data(q)
    assert sign==-1
    a,b=unit(q)
    x,y=u%q,1
    points=set()
    while (x,y) not in points:
        points.add((x,y))
        assert (3*x*x-4*x-6)%q
        x,y=(a*x+t*b*y)%q,(b*x+a*y)%q
    assert (x,y)==(u%q,1)
    print('prime',q,'locally possible U',roots,'actual orbit size',len(points),'equation hits',0)
