"""Exact finite divisor-row calculations for mixed three-prime completions."""
from itertools import combinations_with_replacement
from math import gcd

def coefficients(m):
    sums = {0}
    for coin in range(1, m):
        if m % coin == 0:
            sums.update([value + coin for value in sums])
    assert max(sums) < m
    return sums

def phases(m):
    digits = coefficients(m)
    exceptional = {}
    largest_good = 0
    for r in range(2, m, 3):
        if gcd(r, m) != 1:
            continue
        degrees = {i + j for i in digits for j in [(-r * i) % m] if j in digits}
        anchors = sorted({v + k * m for v in degrees for k in range(4) if v + k * m <= 3*m})
        assert anchors[0] == 0 and anchors[-1] == 3*m
        gaps = [(a,b) for a,b in zip(anchors, anchors[1:]) if 3*(b-a) >= m]
        if gaps:
            exceptional[r] = gaps
        largest_good = max(largest_good, *(b-a for a,b in zip(anchors,anchors[1:]) if 3*(b-a)<m))
    inv2 = (m+1)//2
    assert set(exceptional) == {2,inv2}
    assert exceptional[2] == exceptional[inv2] and len(exceptional[2])==1 and exceptional[2][0][0]==0
    edge = exceptional[2][0][1]
    triple = {}
    for r,s in combinations_with_replacement((2,inv2),2):
        best = min((i+j+k, i,j,k) for i in digits for j in digits for k in [(-r*i-s*j)%m] if k in digits and i+j+k)
        triple[r,s] = best
    bridge=triple[2,inv2][0]
    assert 3*bridge<m and 3*(edge-bridge)<m
    print('denominator',m,'digits',len(digits),'strict gap maximum',largest_good,'exceptional first edge',edge,'three-row minima',triple)
    return edge

def center_classes(m):
    classes=[]
    for v in range(m):
        if v%3==0:
            continue
        b=4-6*v
        for a in range(m):
            n=2*a*(a+b)+24*v*v-29*v+4
            if n%3:
                continue
            u=n+2*v
            primes=[(u-a)%m,u%m,(u+a+b)%m]
            if any(gcd(x,m)>1 for x in primes):
                continue
            pos=[x for x in primes if x%3==1]
            neg=[x for x in primes if x%3==2]
            if len(neg)==1 and pos[0]==pos[1] and (pos[0]==2*neg[0]%m or neg[0]==2*pos[0]%m):
                classes.append((v,a))
    allowed={v for v,a in classes}
    first=next(v for v in range(-3,-4*m-4,-4) if v%m in allowed)
    print('midpoint classes',m,len(classes),sorted(allowed),'first negative v',first,'excess margin',first+first*(first-1)*(5-8*first))
    if m==45:
        assert len(classes)==9 and allowed=={1,5,16,20,31,35} and first==-55
        print('mod 45 pairs',classes)

if __name__=='__main__':
    for modulus in (45,135,189,225,819):
        phases(modulus)
        center_classes(modulus)
