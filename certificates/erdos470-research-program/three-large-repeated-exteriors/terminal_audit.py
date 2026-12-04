"""Reconstruct the terminal base from z modulo 2*sigma(H) on the upper interval."""
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import numpy as np

H = 3**7 * 7**3 * 13**4 * 19**3
S = prod((p**(a+1)-1)//(p-1) for p,a in ((3,7),(7,3),(13,4),(19,3)))
M = 2*S
cutoff = 8_000_000_000
area = S * 3_600_001 * 250_669_917 // 2
limit = isqrt(area) + 2
max_z = area // cutoff**2 + 2

def fibers(f, from_body):
    tab = {}
    for x in range(1,f):
        if gcd(x,f)>1:
            continue
        a,b = (x,x*x+x+1) if from_body else (x-1,x*x)
        if gcd(b,f)==1:
            tab.setdefault(a*pow(b,-1,f)%f, []).append(x)
    return tab

out = (625,4096,41,181,30941)
body = (2187,343,28561,6859)
assert prod(out)==M and M>limit and prod(body)==H
tables = {f:fibers(f,f in body) for f in out + body}
valid = {f:np.array([int(i in tables[f]) for i in range(f)],dtype=bool) for f in out+body}
basis = [(M//f)*pow(M//f,-1,f) for f in out]
roots = [{z:[x*c%M for x in v] for z,v in tables[f].items()} for f,c in zip(out,basis)]
# All even z whose class modulo 3^7 occurs in the body equation.
stride = 2*body[0]
initial = np.array([z for z in range(0,stride,2) if valid[body[0]][z%body[0]]],dtype=np.int64)
step = stride*128
offsets = (np.arange(128,dtype=np.int64)[:,None]*stride+initial).ravel()
viable = inspected = survivors = 0
out_path = Path(__file__).with_name('largest-upper-audit-survivors.txt')
for start in range(0,max_z+1,step):
    a=start+offsets
    for f in (7**3,13**4,19**3,5**4,41,181,30941,4096):
        a=a[valid[f][a%f]]
        if not len(a):
            break
    for raw in a:
        z=int(raw)
        if z<1 or z>max_z:
            continue
        viable+=1
        for row in product(*(t[z%f] for f,t in zip(out,roots))):
            q=sum(row)%M
            if not cutoff<q<=limit or z*q*q>area+q-1:
                continue
            inspected+=1
            if (z*(q*q+q+1)-q)%H==0:
                survivors+=1
                with out_path.open('a') as fh:
                    print(q,z,file=fh)
print('q >',cutoff,'z <=',max_z,'local classes',viable,'reconstructed q within size',inspected,'both',survivors)
