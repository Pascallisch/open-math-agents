"""Independent exact controls for clustered arbitrary support and mixed powers."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt, prod


def primes(limit):
    mask=bytearray(b'\1')*(limit+1);mask[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if mask[p]: mask[p*p:limit+1:p]=b'\0'*((limit-p*p)//p+1)
    return [p for p in range(3,limit+1,2) if mask[p]]


def finite_seed(x,C,k):
    # Deliberately use a non-progression, independently thinned prime list.
    S=[p for p in primes(C*x) if p>=x and p%13 not in (1,5,7) and p%7!=2]
    all_pairs=defaultdict(list)
    for u,v in zip(S[::2],S[1::2]): all_pairs[v-u].append((u,v))
    d=max(all_pairs,key=lambda d:len(all_pairs[d]));pairs=all_pairs[d]
    L=min(len(pairs)//(k+1),len(S)//(8*(k+1)))
    assert L>=2
    groups=[pairs[i*L:(i+1)*L] for i in range(k+1)]
    reserve=set(S)-{v for group in groups for pair in group for v in pair}

    def bare(group):
        G={v for pair in group for v in pair}; A=sum(u for u,_ in group)
        def choose(j):
            assert 0<=j<=L
            return {pair[i<j] for i,pair in enumerate(group)}
        return G,A,L,choose

    G,A,W,choose=bare(groups[0]); gaps=[]
    for group in groups[1:]:
        bins=defaultdict(list)
        for p in reserve: bins[(p-x)//L].append(p)
        row=max(bins.values(),key=lambda s:max(s)-min(s));u=min(row);v=max(row)
        D=v-u;assert 1<D<=L
        reserve.remove(u);reserve.remove(v);gaps.append(D)
        J,B,_,side=bare(group)
        assert not any(c%u==0 or c%v==0 for c in G)
        scaled={p*c for p,c in product((u,v),G)}
        assert len(scaled)==2*len(G) and not (scaled&J)
        def fuse(z,G=G,choose=choose,W=W,D=D,side=side,u=u,v=v):
            i=min(W,z//D);j=z-D*i
            keep=choose(i)
            return {c*(v if c in keep else u) for c in G}|side(j)
        G,A,W,choose=scaled|J,u*sum(G)+D*A+B,D*W+L,fuse

    R=defaultdict(list)
    for p in reserve:R[p%d].append(p)
    c=max(R,key=lambda j:len(R[j]));tail=sorted(R[c])[:d-1]
    assert len(tail)==d-1 and len({t%d for t in tail})<=1
    offsets={0:0}; value=0
    for i,p in enumerate(tail,1):value+=p;offsets[value%d]=i
    assert len(offsets)==d and value<d*W
    for t in [A+value+(d*W-value)*j//30 for j in range(31)]:
        extra=tail[:offsets[(t-A)%d]];z,w=divmod(t-A-sum(extra),d)
        assert w==0 and 0<=z<=W
        chosen=choose(z)
        assert chosen<=G and not set(extra)&G and sum(chosen)+sum(extra)==t
    print(f'Arbitrary prime shell x={x} C={C}, n={len(S)}, gap={d}, L={L}, amplifier gaps={gaps}, ordinary span={d*W-value}; 31 exact reconstructions')


finite_seed(50000,3,6)

# Exact finite mixed-power completion, checked in grade order even when the
# asymptotic constants are not invoked. Every unallocated row stays distinct.
p=(5,7,11,13,17,19,23);cap=(2,1,3,1,2,2,3)
v=lambda e:prod(q**a for q,a in zip(p,e))
proper=sorted((sum(e),v(e)) for e in product(*(range(a+1) for a in cap)) if e!=cap)
assert len({d for _,d in proper})==1727
G={d for _,d in proper if d<=350}
bits=1
for d in G:bits|=bits<<d
g,U=16,4203
assert (bits>>g)&((1<<(U-g+1))-1)==(1<<(U-g+1))-1
for _,d in proper:
    if d not in G:
        assert d<=U-g+1;U+=d
s0=sum(d for _,d in proper)
assert s0==prod(sum(q**j for j in range(a+1)) for q,a in zip(p,cap))-v(cap)
assert U>=s0-g

# Check both exact predecessor constructions by independent factor-vector sets.
for e in ((2,1,3,1,2,2,2),(0,0,3,0,0,0,3)):
    D=v(e); j=sum(e)-1; out=set()
    if sum(bool(a) for a in e)>3:
        u=next(i for i,a in enumerate(e) if a<cap[i]);cnt=0
        for i,l in combinations([i for i,a in enumerate(e) if a and i!=u],2):
            w=list(e);w[i]-=1;w[l]-=1;w[u]+=1
            assert sum(w)==j and all(0<=a<=b for a,b in zip(w,cap));out.add(v(w));cnt+=1
    else:
        lower=(0,0,3,0,0,0,0);cnt=0
        for i,l in combinations([i for i,a in enumerate(e) if not a],2):
            w=[a-b for a,b in zip(e,lower)];w[i]+=1;w[l]+=1
            assert sum(w)==j and all(0<=a<=b for a,b in zip(w,cap));out.add(v(w));cnt+=1
    assert len(out)==cnt and all(v(cap)%d==0 and d<D for d in out)
    print(f'Exact predecessor moves: degree {j+1}, support {sum(bool(a) for a in e)}, {cnt} distinct degree-{j} divisors')

# Confirm optional attachment of independent prime powers to the actual center.
U=s0-g
for q,a in ((29,2),(31,3),(37,1)):
    assert U-g>=q*g-1
    for j in range(1,a+1):assert U*sum(q**i for i in range(j))-g>=q**j*g-1
    U*=sum(q**i for i in range(a+1))
print(f'Mixed-power P0={v(cap)}, complete proper center g={g}; three optional block folds, exact final span={U-g}')
