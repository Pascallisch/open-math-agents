"""Exact omitted-prime, power-row and supplier-shell controls."""
from bisect import bisect_left
from math import gcd, isqrt, prod


def prime_list(limit):
    mask=bytearray(b'\1')*(limit+1)
    mask[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if mask[p]: mask[p*p:limit+1:p]=b'\0'*((limit-p*p)//p+1)
    return [p for p in range(3,limit+1,2) if mask[p]]


x,M,d=100000,4,6
all_p=[p for p in prime_list(500000) if p%M==1 and p>=x]
# Remove distributed primes and erase three whole auxiliary tiles.
removed={p for i,p in enumerate(all_p) if i%40==0 or 3*x//2<p<3*x//2+750}
ps=[p for p in all_p if p not in removed]
base=[p for p in ps if x<=p<=5*x//4]
repeated=[(p,q) for p,q in zip(base[::2],base[1::2]) if q-p==M*d]
n=len(repeated);assert n>0
step=250
aux={};busy=set()
for residue in (3,2):
    selected=[]
    for j,t in enumerate(range(3*x//2,7*x//4,step)):
        if j in busy:continue
        local=[p for p in ps[bisect_left(ps,t):bisect_left(ps,t+step)]]
        matches=[(q-p,p,q) for k,p in enumerate(local) for q in local[k+1:] if (q-p)//M%d==residue]
        if matches:
            _,p,q=min(matches)
            selected.append((p,q));busy.add(j)
            if len(selected)==d-1:break
    assert len(selected)==d-1
    aux[residue]=selected
assert gcd(d,3,2)==1 and gcd(3,d)>1 and gcd(2,d)>1
incs=[q-p for p,q in repeated+aux[3]+aux[2]]
bound=sum(q-p for p,q in aux[3]+aux[2]);top=n*M*d
assert bound<top

triples=[]
for t in range(2*x,9*x//4-8*step,10*step):
    lo=t+3*step;hi=t+4*step
    a=[p for p in ps[bisect_left(ps,lo):bisect_left(ps,hi)] if p>lo]
    lo=2*t+5*step;hi=2*t+6*step
    c=[p for p in ps[bisect_left(ps,lo):bisect_left(ps,hi)] if p>lo]
    if len(a)>=2 and c:triples.append((a[0],a[1],c[-1]))
    if len(triples)==M-1:break
assert len(triples)==M-1
# Use closest matches within disjoint bands to give a nonempty finite interval.
if bound+sum(a+b-c for a,b,c in triples)>=top:
    slots=[]
    source=[p for p in ps if 2*x<p<9*x//4]
    for a,b in zip(source[::2],source[1::2]):
        c=ps[bisect_left(ps,a+b)-1]
        if 3*x<c<a+b:slots.append((a+b-c,a,b,c))
    triples=[];used=set()
    for _,a,b,c in sorted(slots):
        if not ({a,b,c}&used):triples.append((a,b,c));used.update((a,b,c))
        if len(triples)==M-1:break
assert len(triples)==M-1
changes=[a+b-c for a,b,c in triples]
assert all(v>0 and v%M==1 for v in changes)
atoms=[p for pair in repeated+aux[3]+aux[2] for p in pair]+[p for t in triples for p in t]
assert len(set(atoms))==len(atoms) and not set(atoms)&removed
# Exact switch-sum bitset, independent of the choice rule selecting residue representatives.
bits=1
for v in incs+changes:bits|=bits<<v
lower=bound+sum(changes);assert lower<top
assert (bits>>lower)&((1<<(top-lower+1))-1)==(1<<(top-lower+1))-1
print(f'Thinning control: removed {len(removed)} progression primes, {n} base pairs, both nonunit lifts 3 and 2 mod 6, {len(triples)} triples, ordinary span {top-lower}; exact bitset match')


def powers_control(q,a,g):
    ground=[u for u in range(1,26,2) if u%q]
    bits=1
    for u in ground:bits|=bits<<u
    U=next(i-1 for i in range(g,sum(ground)+2) if (bits>>i)&1==0)
    assert U-g>=q*g-1
    coins=[q**j*u for j in range(a+1) for u in ground]
    assert len(coins)==len(set(coins))
    bits=1
    for u in coins:bits|=bits<<u
    top=U*sum(q**j for j in range(a+1)); span=top-g+1
    assert (bits>>g)&((1<<span)-1)==(1<<span)-1
    print(f'Exact optional power fold q={q}, a={a}, initial [{g},{U}], final [{g},{top}]')


powers_control(5,4,7)
powers_control(11,3,3)

# Compute the supplier graph literally, destroy exactly its union, and check odd valuations.
x,Y=101,16000
ps=[p for p in prime_list(Y) if p%4==1]
left=[r for r in ps if 2*x<=r<=3*x]
right=[q for q in ps if Y//2<q<=Y]
edges={r:{q for q in right if (q+1)%r==0} for r in left}
union=set().union(*edges.values())
assert union and all(not (ss&(set(right)-union)) for ss in edges.values())
assert max(sum(q in ss for ss in edges.values()) for q in union)<=2
for r,ss in edges.items():
    for q in ss:
        assert all(sum(pow(q,j,r) for j in range(a+1))%r==int(a%2==0) for a in (1,2,3,4,5))
print(f'Supplier-shell control: {len(left)} bases, {len(right)} eligible suppliers, {sum(map(len,edges.values()))} edges, union deletion {len(union)} primes deletes every link; parity controls agree')
