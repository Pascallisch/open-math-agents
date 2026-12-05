"""Find one exact nonempty control per first abundant exponent for the center criterion."""
from math import isqrt

def divisors(n):
    low = [i for i in range(1,isqrt(n)+1) if n%i == 0]
    return low + [n//i for i in reversed(low) if i*i != n]

seen = set()
for h in range(15,150000,30):
    ds = divisors(h)
    s, sigma = sum(ds[:-1]), sum(ds)
    d = h-s
    if d<=0:
        continue
    fringe = 23
    for q in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59):
        t = 2*h-d*q
        if h%q==0 or t<=0 or s<(q+2)*fringe-1 or (s-fringe)*(q+1)<sigma or s-2*fringe+1<q:
            continue
        e, excess = 0, -d
        while excess < 0:
            excess = q*excess+sigma
            e += 1
        if e in seen or excess < fringe:
            continue
        sums = 1
        for v in ds[:-1]:
            sums |= sums<<v
        width = s-2*fringe+1
        mask = (1<<width)-1
        if (sums>>fringe)&mask != mask:
            continue
        # Independently find the actual two subset sums for this excess.
        digits = next((excess-q*b,b) for b in range(min(s,excess//q)+1)
                      if 0<=excess-q*b<=s and (sums>>(excess-q*b))&1 and (sums>>b)&1)
        assert sigma*sum(q**i for i in range(e+1))-2*h*q**e == excess
        print(h,q,e,excess,s,d,digits)
        seen.add(e)
