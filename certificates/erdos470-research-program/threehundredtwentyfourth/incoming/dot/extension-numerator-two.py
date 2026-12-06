"""Independent prime-power and sigma replay for saturation numerator two."""
from array import array
from math import isqrt

B, H = 200000760000723, 10**28
cap = (5*B-1)//8
q = 5**20
amin = 1
bound = isqrt(cap//13)
lim = 46415
assert lim**3 <= B//2-1 < (lim+1)**3
P = bytearray(b'\1')*(bound+1)
P[:2] = b'\0\0'
P[4::2] = bytes((bound-4)//2+1)
for r in range(3,isqrt(bound)+1,2):
    if P[r]:
        P[r*r::2*r] = bytes((bound-r*r)//(2*r)+1)
powers, tall = 0, []
for r in range(3,lim+1,2):
    if not P[r]:
        continue
    y, j = r**3, 3
    while y <= B//2-1:
        powers += 1
        if y*y*r >= (r-1)*H:
            tall.append((r,j,y))
        y *= r
        j += 1
assert tall == [(5,20,q)]

# Multiply each prime-power Euler factor at exactly its valuation.
s = array('Q',[1])*(bound+1)
for r in range(3,bound+1,2):
    if not P[r] or r == 5:
        continue
    y = r
    while y <= bound:
        value = (r*y*y-1)//(r-1)
        for t in range(y,bound+1,2*y):
            if (t//y)%r:
                s[t] *= value
        y *= r
assert s[1] == 1 and s[3] == 13 and s[21] == 741 and s[49] == 2801

sol = []
raw_integrals = []
singletons = integral = repeated = 0
for x in range(1,bound+1,2):
    if x % 5 == 0:
        continue
    singletons += 1
    u = x*x
    d = 8*u-5*s[x]
    if d <= 0:
        continue
    r, z = divmod(5*s[x]-2,d)
    if z == 0:
        raw_integrals.append((x,r))
    if z or r < 13 or r%4 != 1 or x%r == 0 or not amin <= u*r <= cap:
        continue
    integral += 1
    prime = P[r] if r <= bound else all(r%t for t in range(3,isqrt(r)+1,2))
    if prime:
        assert 5*s[x]*(r+1) == 8*u*r+2
        sol.append((r,1,x))
for b in (5,9):
    for r in range(13,46416,4):
        v = r**b
        if v > cap:
            break
        if not P[r]:
            continue
        bottom = isqrt((amin-1)//v)+1
        top = isqrt(cap//v)
        for x in range(bottom|1,top+1,2):
            if x%5 == 0 or x%r == 0:
                continue
            repeated += 1
            sigma = s[x]*(r*v-1)//(r-1)
            if 5*sigma == 8*x*x*v+2:
                sol.append((r,b,x))
assert raw_integrals==[(1,1),(3,9),(33,129),(4323,17289)]
assert sol == [] and singletons==1240350 and repeated==13081
print('raw singleton integral pairs',raw_integrals)
p0 = next(p for p in range(10**7+1,10**7+50,2) if all(p%t for t in range(3,isqrt(p)+1,2)))
assert p0==10000019 and 2*p0*p0==B-1 and 5*B*B<24*H
print('prime gap endpoint',p0,B)
print(f'{powers=} {tall=} {singletons=} {integral=} {repeated=} {sol=}')
