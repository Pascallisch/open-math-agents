"""Exact all-exponent exclusion on the remaining maximal D=4 core supports."""
from fractions import Fraction as Q
from math import isqrt, prod


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def geo(p,e):
    return (p**(e+1)-1)//(p-1)


def solve(q,r):
    # A core here is 3^a 5^b q^c r^e, with a,b,c positive even and e=1 mod4.
    ps=(3,5,q,r); fixed={}; solutions=set(); states=0

    def rec(H,S,ids,floors):
        nonlocal states
        states+=1
        if not ids:
            if 2*H-S==4: solutions.add(tuple(fixed[i] for i in range(4)))
            return
        # Fixed support maximal prime in an unfixed coordinate prevents B=2.
        cap=Q(S,H)*prod(Q(ps[i],ps[i]-1) for i in ids)
        assert cap!=2
        minimum=H*prod(ps[i]**floors[i] for i in ids)
        low=Q(S,H)*prod(Q(geo(ps[i],floors[i]),ps[i]**floors[i]) for i in ids)
        if low>=2 or (cap<2 and (2-cap)*minimum>4):return
        # The common tail of the box is impossible; peel its disjoint slabs.
        end=floors.copy()
        while True:
            if cap>2:
                if Q(S,H)*prod(Q(geo(ps[i],end[i]),ps[i]**end[i]) for i in ids)>=2:break
            elif (2-cap)*H*prod(ps[i]**end[i] for i in ids)>4:break
            for i in ids:end[i]+=4 if i==3 else 2
        next_floors=floors.copy()
        for i in ids:
            p=ps[i]; step=4 if i==3 else 2
            for e in range(floors[i],end[i],step):
                fixed[i]=e
                rec(H*p**e,S*geo(p,e),tuple(j for j in ids if j!=i),next_floors)
                fixed.pop(i)
            next_floors[i]=end[i]

    rec(1,1,tuple(range(4)),[2,2,2,1]); return states, sorted(solutions)


supports=[(q,r) for q in (17,19,23) for r in range(37,16*(q-1)//(q-16)+1)
          if prime(r) and r%12==1 and r%5!=4]
assert supports==[(17,37),(17,61),(17,73),(17,97),(17,157),(17,181),(17,193),(17,241),
                 (19,37),(19,61),(19,73),(23,37)]
all_states=0
for q,r in supports:
    n,hits=solve(q,r)
    assert not hits,(q,r,hits)
    print(q,r,n,'states; no solutions')
    all_states+=n
print(len(supports),'supports and',all_states,'exact states, with no bound on input exponents')
