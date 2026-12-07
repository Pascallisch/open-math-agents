"""Independent small-modulus verification of Dot's R345 refinement."""
from math import gcd,lcm
pal={}
for E,m in ((5,40),(7,56)):
    # (-8E/r) = (-1/r)*(2/r)*(E/r); E=7 reciprocity contributes another (-1/r).
    rows=[]
    for r in range(1,m):
        if gcd(r,m)>1:continue
        neg=1 if r%4==1 else -1
        two=1 if r%8 in (1,7) else -1
        leg=1 if r%E in {z*z%E for z in range(1,E)} else -1
        if neg*two*leg*(neg if E==7 else 1)==1:rows.append(r)
    pal[E]=rows
    print('palette',E,rows)
for E in (5,7):
    for p in (1,9):
        hits=[a for a in range(0,16,2)
              if sum(pow(p,k,16) for k in range(a+1))%16==(2+p*E)%16]
        assert hits==([6] if E==5 else [8 if p==1 else 0])
        print(E,p,hits)
r5=[r for r in pal[5] if r%5==1]
assert r5==[1,11] and {r%8 for r in r5}=={1,3}
assert {x*y%8 for x in (1,3) for y in (1,3)}=={1,3}
assert sum(pow(1,k,8) for k in range(5))%8==5
print('dominant E5: 5 divides no exponent successor')
