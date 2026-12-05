from math import isqrt, gcd
from bisect import bisect_right
M=225; S=403; E=292
ps=[p for p in range(3,3000,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
Y=1
for d in range(1,M+1):
    if M%d==0:Y|=Y<<d
assert S==sum(d for d in range(1,M+1) if M%d==0)

def crossing(p,qs):
    x=S*p;y=2*M*(p-1)
    for i,q in enumerate(qs,1):
        x*=q;y*=q-1
        if x>y:return i,q
    raise AssertionError('Increase prime table')

def odd_eligible(p):
    return p%4==1 and all(pow(-2*E*p,(r-1)//2,r)==1 for r in [13,31])

def odd_output_factors(n):
    while n%2==0:n//=2
    out=[]
    for l in ps:
        if l*l>n:break
        if n%l==0:
            out.append(l)
            while n%l==0:n//=l
    if n>1:out.append(n)
    return out

def self_output_ok(p):
    return all(l not in (3,5,73) and pow(146,(l-1)//2,l)==1 for l in odd_output_factors(p+1))

qhi=ps[bisect_right(ps,E):]
assert qhi[0]==293
later_kernel=next(q for q in qhi if odd_eligible(q))
assert later_kernel==373
self_late=next(q for q in qhi if odd_eligible(q) and self_output_ok(q))
assert self_late==1117
for p in (101,103,107,109,113):
    V=Y|(Y<<p)
    assert p in ps and 3*p>E and not V>>E&1
    early=[q for q in ps if p<q<=E and not (V>>(E-q)&1)]
    assert early==([281] if p in (101,103,107) else [181,281])
    assert all(q+r>E or not (Y>>(E-q-r)&1) for i,q in enumerate(early) for r in early[i+1:])
    bare_no_early=crossing(p,qhi)
    k,last=crossing(p,early+qhi)
    forced_order=[self_late]+[q for q in early+qhi if q!=self_late]
    forced_k,forced_last=crossing(p,forced_order)
    assert forced_k=={101:41,103:41,107:41,109:39,113:40}[p]
    low_odd=[q for q in [p]+early if odd_eligible(q)]
    assert low_odd==([p] if p in (101,113) else [])
    assert not [q for q in low_odd if self_output_ok(q)]
    # All permitted lower primes are used in the optimistic maximum.
    assert k>len(early)
    print(p,'early',early,'total fresh after p ≥',k,'above E ≥',k-len(early),'last',last,'without early',bare_no_early,'core-only odd base ≤E',low_odd,'forced odd base: total ≥',forced_k,'above E ≥',forced_k-len(early))
print('first passing core-output tests',later_kernel,'first also passing every self-output test',self_late)
