"""Meet two arbitrary noncubic inputs using the full finite interval of primes."""
import gzip
import json
from math import prod
from pathlib import Path
import numpy as np
from sympy import factorint, isprime
from cofactor_pair_window import primes


V=3003**2
Y=2*(V-832)
X=22022
BASE=[9534869,9642263,9116663,9258959]
OPTIONS=[9061571,9948713,9812969,9763157,9705533]
FULL_FOUR=[11603411,9534869,10113869,13181633]
EXTRA_CARDS={
    11603411:[[l,1] for l in [37,151,157,241,613,1039]],
    10113869:[[l,1] for l in [181,199,367,577,13411]],
    13181633:[[l,1] for l in [109,631,673,1489,2521]],
}


def solve(old, data, fresh, planted=None):
    # At 19 and 61 the same condition follows from B=1 mod 22021 and X=1 there.
    outputs=sorted({19,61}|{l for t in old for l,_ in data[t]})
    fast=[l for l in outputs if l<=50000]
    assert len(fast)<=32
    width=len(fast)
    all_bits=np.uint64((1<<width)-1)
    first=np.zeros(len(fresh),dtype=np.uint64)
    second=np.zeros(len(fresh),dtype=np.uint64)
    target=[0,0]
    prior=X*prod(t*t for t in old)
    if planted is not None:
        q,r=planted
        prior=pow(q,2)*r
    for i,l in enumerate(fast):
        degree=(l-1)//3
        root=next(pow(x,degree,l) for x in range(2,l) if pow(x,degree,l)!=1)
        table=np.fromiter((pow(x,degree,l) for x in range(l)),np.uint64,l)
        images=table[fresh%l]
        first|=np.where(images==root,np.uint64(1<<i),np.uint64(0))
        second|=np.where(images==root*root%l,np.uint64(1<<i),np.uint64(0))
        image=pow(prior%l,degree,l)
        if planted is None:
            image=pow(image,-1,l)
        if image==root: target[0]|=1<<i
        elif image!=1: target[1]|=1<<i
    ones,twos=map(np.uint64,target)
    zeros=all_bits^ones^twos
    code=(first<<np.uint64(width))|second
    order=np.argsort(code)
    sorted_codes=code[order]
    old_set=set(old)
    latent=[]
    zero=not any(pow(prior%l,(l-1)//3,l)!=1 for l in outputs)
    def full(q,a,r,b):
        if any(x in old_set for x in (q,r) if x):
            return False
        for l in outputs:
            if q%l==0 or r%l==0:
                return False
            left=pow(q,a,l)*pow(r,b,l)%l
            if planted is None: left=left*(prior%l)%l
            else: left=left*pow(prior,-1,l)%l
            if pow(left,(l-1)//3,l)!=1:
                return False
        return True
    single=[]
    for exponent,(s1,s2) in ((1,(ones,twos)),(2,(twos,ones))):
        key=(s1<<np.uint64(width))|s2
        for j in order[np.searchsorted(sorted_codes,key):np.searchsorted(sorted_codes,key,side='right')]:
            q=int(fresh[j])
            if full(q,exponent,1,0): single.append([q,exponent])
    candidates=0
    for a,(minus_one,minus_two) in ((1,(second,first)),(2,(first,second))):
        no=all_bits^minus_one^minus_two
        need_first=(zeros&minus_one)|(ones&no)|(twos&minus_two)
        need_second=(zeros&minus_two)|(twos&no)|(ones&minus_one)
        for b,(s1,s2) in ((1,(need_first,need_second)),(2,(need_second,need_first))):
            wanted=(s1<<np.uint64(width))|s2
            lo=np.searchsorted(sorted_codes,wanted)
            hi=np.searchsorted(sorted_codes,wanted,side='right')
            for i in np.flatnonzero(hi>lo):
                q=int(fresh[i])
                for j in order[lo[i]:hi[i]]:
                    r=int(fresh[j])
                    if q>=r or q in old_set or r in old_set:
                        continue
                    candidates+=1
                    if full(q,a,r,b): latent.append([q,a,r,b])
    obstructions=[]
    visibly_possible=[]
    if planted is None:
        for q,a,r,b in latent:
            witness=None
            for base,e in ((q,a),(r,b)):
                if e!=2:
                    continue
                phi=base*base+base+1
                factors=factorint(phi)
                assert prod(l**j for l,j in factors.items())==phi
                for l in sorted(factors):
                    assert isprime(l)
                    if pow(182,(l-1)//2,l)!=1 or (l!=3 and
                            pow(prior*pow(q,a,l)*pow(r,b,l),(l-1)//3,l)!=1):
                        witness=[base,l]
                        break
                if witness:
                    break
            if witness: obstructions.append([q,a,r,b,*witness])
            else: visibly_possible.append([q,a,r,b])
    final=[s for s in visibly_possible if
           sum(e==1 and t%3==1 for t,e in ((s[0],s[1]),(s[2],s[3])))%2==0]
    return dict(old=old,rows=len(outputs),indexed_rows=width,zero=zero,
                one=single,fast_pair_matches=candidates,survivors=latent,
                mandatory_output_rejections=obstructions,
                after_mandatory_outputs=visibly_possible,after_stationarity_mod3=final)


def main():
    with gzip.open(Path(__file__).with_name('cofactor-stationary-inputs-10m.jsonl.gz'),'rt') as source:
        data=dict(json.loads(line) for line in source)
    for t,card in EXTRA_CARDS.items():
        assert isprime(t) and prod(l**e for l,e in card)==t*t+t+1
        assert all(isprime(l) and pow(182,(l-1)//2,l)==1 for l,e in card)
        data[t]=card
    fresh=np.array(primes(V+1,Y),dtype=np.int64)
    four=solve(BASE,data,fresh)
    tested=[]
    for t in OPTIONS:
        row=solve(BASE+[t],data,fresh)
        tested.append(row)
        if not row['survivors'] and not row['one'] and not row['zero']:
            break
    if tested[-1]['survivors']:
        tested.append(solve(BASE+[9061571,9098447],data,fresh))
    final=tested[-1]
    planted=solve(final['old'],data,fresh,(int(fresh[0]),int(fresh[1])))
    assert [int(fresh[0]),2,int(fresh[1]),1] in planted['survivors']
    four_bounded=solve(FULL_FOUR,data,fresh)
    assert (four_bounded['rows'],len(four_bounded['survivors']),
            len(four_bounded['mandatory_output_rejections']))==(23,11,9)
    assert not four_bounded['zero'] and not four_bounded['one'] and not four_bounded['after_stationarity_mod3']
    print(json.dumps(dict(prime_count=len(fresh),first=int(fresh[0]),last=int(fresh[-1]),
          four=four,larger=tested,planted=planted,four_bounded=four_bounded,
          extra_factor_cards=EXTRA_CARDS),separators=(',',':')))


if __name__=='__main__':
    main()
