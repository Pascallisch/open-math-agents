"""Independent interval-union replay of Duet's low band; no NumPy or remote code."""
from math import isqrt
H=906465
divs=sorted({u for d in range(1,isqrt(H)+1) if H%d==0 for u in (d,H//d)})
S=sum(divs); s=S-H
def prime(q):
    return all(q%d for d in range(2,isqrt(q)+1))
def merge(ranges):
    out=[]
    for a,b in sorted(ranges):
        if out and a<=out[-1][1]+1:
            old,end=out[-1]
            out[-1]=(old,max(end,b))
        else:
            out.append((a,b))
    return out
full=[(0,0)]
for d in divs:
    full=merge(full+[(a+d,b+d) for a,b in full])
proper=[(0,0)]
for d in divs[:-1]:
    proper=merge(proper+[(a+d,b+d) for a,b in proper])
F=92
assert any(a<=F and s-F<=b for a,b in proper)
base=[(a,min(120,b)) for a,b in proper if a<=120]
assert s==786975 and S==1693440
holes_by_prime={}
for q in range(s-230,s+60):
    if not prime(q):continue
    assert H+F<=2*q<=H+s-2*F+1 and q>=H-s+2*F-1
    total=q*s+H+s
    assert q*(F+2)*2<=total<=2*(q*(s-F+1)-1)
    assert F+2<120 and 240*q<total
    merged=merge([(a+q*t,b+q*t) for u,v in base for t in range(u,v+1) for a,b in full])
    lo=0; top=120*q; holes=[]
    for a,b in merged:
        if a>lo:holes.extend(range(lo,min(a,top+1)))
        lo=b+1
        if lo>top:break
    if lo<=top:holes.extend(range(lo,top+1))
    holes_by_prime[q]=holes
    print(q,len(holes),holes[:12],any(b==a+1 for a,b in zip(holes,holes[1:])))
old=[2,14,17,70,73,85,88,91]
assert all(holes_by_prime[q]==old for q in [786803,786823,786833,786859,786881])
assert 786829+73 in holes_by_prime[786829] and len(holes_by_prime[786887])>8
assert all(not any(b==a+1 for a,b in zip(v,v[1:])) for q,v in holes_by_prime.items() if s-183<=q<=s)
assert min(q for q,d in holes_by_prime.items() if any(b==a+1 for a,b in zip(d,d[1:])))==786979
