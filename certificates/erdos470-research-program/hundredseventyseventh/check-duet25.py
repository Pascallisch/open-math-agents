"""Verify literal digit choices, including finite moving-offset countercontrols."""
from math import isqrt
H0=906465;Z0={2,14,17,70,73,85,88,91}
offsets=[158,164,166,172,176,184,188,202,206,208]

def J(H,s,q,c,P):
    return {j for j in range((H+s-c)//q+1) if c+j*q in P or c+j*q-H in P}

def proper(n):
    divs=sorted({z for r in range(1,isqrt(n)+1) if n%r==0 for z in (r,n//r)}-{n})
    bits=1
    for x in divs:bits|=bits<<x
    total=sum(divs)
    P={x for x in range(total+1) if bits>>x&1}
    return total,P

def prime(q):return q>=2 and all(q%p for p in range(2,isqrt(q)+1))
clean=dead=0
for H in range(3,1800,2):
    s,P=proper(H)
    if s>=H:continue
    d=H-s
    Z={x for x in range((s+1)//2) if x not in P}
    F=max(Z,default=1)+1
    all_holes=sorted(set(range(s+1))-P)
    spaced=all(b-a>=3 for a,b in zip(all_holes,all_holes[1:])) and all(c in P for c in range(F,s-F+1))
    for q in range(s+1,H):
        if not prime(q) or H%q==0:continue
        if 2*q>H+s:
            assert all(not J(H,s,q,c,P) for c in range(H+s-q+1,q))
            dead+=1
        a=H-q;m=H+s-2*q
        if not (m>=2*F and a>=2*F and d<=s-2*F and spaced):continue
        classes=[set(),set(),set()]
        for c in range(q):
            j=J(H,s,q,c,P);assert j
            if len(j)==1:classes[next(iter(j))].add(c)
        assert classes==[({m-z for z in Z}|set(range(m+1,a))|{a+z for z in Z}),
                         ({s-z for z in Z}|set(range(s+1,q))), Z]
        clean+=1
print('direct actual divisor-sum checks (clean,dead)',clean,dead)
assert clean and dead
H=100001;s=H-210
# Artificial larger old fringes isolate the exact logical dependence
# on a difference, not an assumption that these larger points arise
# from the divisors of this test value H.
for Z in (Z0,Z0|{230,388},Z0|{260,430,464},Z0-{73,85,70,88}):
    P=set(range(s+1))-Z-{s-z for z in Z}
    for a in offsets:
        q=H-a;mu=2*a-210
        empty={c for c in range(q) if not J(H,s,q,c,P)}
        expected={c for c in Z if mu-c in Z}
        low={c for c in Z if c-a in Z}
        expected|=low|{s-c+a for c in low}
        assert empty==expected
assert [a for a in offsets if any(2*a-210-z in Z0 for z in Z0)]==[184]
print('moving-offset exact masks: 40 profile/offset controls')
