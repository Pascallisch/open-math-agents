"""Exact positive-integer obstructions to the director's J=2,4 conics."""
from math import isqrt

# The first conic has no integral point, independently of any size or sign.
assert all((6*t*t-r*t-4*r*r-3*r-2) % 25 for r in range(25) for t in range(25))
print('J=2 residues modulo 25: zero')

D, U, V = 217, 3844063, 260952
assert U*U - D*V*V == 1

# First norm (negative), with positive selected real branch.
N = 13488
cap = isqrt((N*(U+1))//(2*D))
seeds = []
for y in range(1, cap+1):
    square = D*y*y-N
    if square < 0:
        continue
    x = isqrt(square)
    if x*x == square:
        seeds.extend(((x,y), (-x,y)))
step_x, step_y = U % (12*D), U % 12
assert V % 12 == 0 and step_x**2 % (12*D) == step_y**2 % 12 == 1
rows=[]
for sx,sy in seeds:
    x,y=sx,sy
    for phase in range(2):
        if (x-104) % D == 0:
            r = (x-104)//D
            rows.append((sx,sy,phase,r%12,y%12,(y+5*r+4)%12))
        x,y=step_x*x % (12*D),step_y*y % 12
assert len(rows)==6 and all(row[-1] for row in rows)
print('first norm, y cap',cap,'seeds',seeds,'surviving projected rows',rows)

# Second norm (positive), eliminating r instead of t.
N = 17984
cap = isqrt((N*(U-1))//(2*D))
seeds = []
for y in range(-cap,cap+1):
    square=D*y*y+N
    x=isqrt(square)
    if x*x == square:
        seeds.append((x,y))
step_mod=16*D
# Only the two matrix coefficients modulo 16D and 16 are needed.
a,b = (U*U+D*V*V)%step_mod, (2*U*V)%16
assert (a,b) == (1,0)
hits=[]
for sx,sy in seeds:
    x,y=sx,sy
    for phase in range(2):
        if (x+29) % D == 0:
            t=(x+29)//D
            if (y-5*t-7)%16==0:
                hits.append((sx,sy,phase))
        x,y=(U*x+D*V*y)%step_mod,(V*x+U*y)%16
assert not hits
print('second norm, |y| cap',cap,'seeds',seeds,'surviving projected positions',hits)
