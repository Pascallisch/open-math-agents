"""Rule out a low coprime excess, covering the final TWO input primes in one step."""
from math import gcd, isqrt, prod
from check_blind_001 import STEM, next_admissible

rank = 25
levels = [0]*(rank-1)
stems = set()
max_p = max_penultimate = violations = interlopers = projected = 0
max_ratio = (0,1)
max_small_e = {1:0,13:0}
objections = []

def visit(h, s, last, t, first):
    global max_p, max_penultimate, violations, projected, max_ratio, interlopers
    if s >= 2*h:
        return
    levels[t-2] += 1
    if t == 2:
        v, u = s//2, h-s//2
        assert 2*v == s and gcd(h,v) == 1
        p0 = max(last, v//u)+1
        p0 += 1-p0%2
        d0 = u*p0-v
        if u*p0*p0 >= 2*v*p0+v:
            return
        projected += 1
        stems.add(first)
        assert first == STEM+(47,53)
        max_p = max(max_p,last)
        # This also bounds the first remaining prime by 2h/u.
        max_penultimate = max(max_penultimate,(2*h-1)//u)
        if d0 <= p0*(p0+1):
            violations += 1
            if len(objections)<12: objections.append((first,last,p0,d0, v))
            return
        if max_ratio[0]*d0 < max_ratio[1]*p0*(p0+1):
            max_ratio = (p0*(p0+1),d0)
        T1 = (-pow(h,-1,v))%v
        for e in (1,13):
            T = T1 if e==1 else 13*T1%v
            if T*d0 > v*p0*(p0+1) or T <= p0*p0:
                continue
            interlopers += 1
            x = (u*T+e)//v-1
            assert u*T+e == (x+1)*v
            D = x*x-4*T
            if x>0 and D>=0 and isqrt(D)**2==D:
                max_small_e[e] += 1
        return
    q = last+2
    while True:
        q = next_admissible(q,h)
        if q*(2*h-s)>=2*h*t:
            return
        optimistic = [q]
        for j in range(t-1):
            optimistic.append(next_admissible(optimistic[-1]+2,h))
        if s*prod(k+1 for k in optimistic) <= 2*h*prod(optimistic):
            return
        visit(h*q,s*(q+1),q,t-1,first+(q,) if len(first)<9 else first)
        q += 2

visit(1,1,1,rank,())
print('visited by remaining slots',[(i+2,x) for i,x in enumerate(levels)],flush=True)
print('eligible geometric prefixes',projected,'first nine',stems)
print('max prime through rank 23',max_p,'common upper bound for penultimate',max_penultimate)
print('largest T/v rational upper',max_ratio,'failed T<v',violations,objections)
print('residues in candidate size windows',interlopers,'integral root pairs',max_small_e)
assert not violations and not any(max_small_e.values())
assert max_p<150000000 and max_penultimate<300000000
