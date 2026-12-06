"""Exact finite first-crossing certificate using a proper center and optional prime folds."""
from itertools import combinations
from math import isqrt, prod


H,M,x=3,4,29
ps=[];P=B=1
for p in range(x,2500,M):
    if not all(p%d for d in range(2,isqrt(p)+1)):continue
    ps.append(p)
    prevP,prevB=P,B
    P*=p;B*=p+1
    if 4*B>6*P:break
else:raise AssertionError('bound too low')
assert (len(ps),ps[-1])==(175,2441) and ps[-1]%M==1
assert 4*prevB<6*prevP and B<2*P
assert all(4*(B//(p+1))<6*(P//p) for p in ps)
E=4*B-6*P
assert 0<E*ps[-1]<6*P

core=ps[:10]
assert core[-1]==109
P0=prod(core);s0=prod(p+1 for p in core)-P0
proper=sorted(prod(f) for j in range(len(core)) for f in combinations(core,j))
assert len(set(proper))==2**len(core)-1 and sum(proper)==s0
used=[d for d in proper if d<=3000]
seed_bits=1
for v in used:seed_bits|=seed_bits<<v
diff=seed_bits^(seed_bits<<1)
ends=[]
while diff:
    low=diff&-diff
    ends.append(low.bit_length()-1)
    diff^=low
A,B0=max(zip(ends[::2],ends[1::2]),key=lambda ab:ab[1]-ab[0]);B0-=1
assert (len(used),A,B0)==(26,1793,31009)
upper=B0
for v in proper[len(used):]:
    assert v<=upper-A+1
    upper+=v
assert upper==B0+s0-sum(used)
g=max(1,A,sum(used)-B0)
assert (g,A)==(1793,1793) and g<=s0-g<=upper

tail=ps[len(core):]
upper=s0-g
for p in tail:
    assert upper-g>=p*g-1
    upper*=p+1
assert upper==prod(p+1 for p in tail)*(s0-g)
assert g<=E<=upper
print(f'H={H}, modulus={M}, start={x}; exact strict first crossing at prime {ps[-1]}, exterior rank={len(ps)}')
print(f'P0 primes={core}, proper divisor total={s0}, exact center fringe g={g}; all {len(proper)-len(used)} unused coins absorbed')
print(f'{len(tail)} optional row folds verified; E has {len(str(E))} digits and attained upper has {len(str(upper))} digits')
print('Exact interval contains E, so the first crossing is semiperfect.')


def supplier_control(x,limit):
    ps=[]; P=B=1
    for q in range(x+(1-x)%4,limit,4):
        if not all(q%d for d in range(2,isqrt(q)+1)):continue
        ps.append(q);P*=q;B*=q+1
        if 4*B>6*P:break
    else:raise AssertionError('bound too low')
    E=4*B-6*P
    links={r:next((q for q in ps if (q+1)%r==0),None) for r in ps if 2*x<=r<=3*x}
    assert links and all(q is not None and q%4==1 and (q+1)%r==0 for r,q in links.items())
    common=prod(links)
    assert P%common==B%common==E%common==0
    print(f'supplier control x={x}: {len(ps)} primes, last={ps[-1]}, pairs={links}, product={common}; exact product divides E')
    return common


supplier_control(29,2500)
assert supplier_control(101,50000)>101**4
