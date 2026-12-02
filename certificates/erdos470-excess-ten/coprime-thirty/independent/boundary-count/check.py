"""All-size squarefree 61-prime and odd-exponent 38-prime semiperfection test."""
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod

P = [p for p in range(7,4000,2) if all(p%d for d in range(2,isqrt(p)+1))]
MANDATORY = (7,11,17,19,23,29,31,47,53,59,71,73,79,89,103,107,127,149,163,179,
             191,193,199,233,239,257,269,277,311,313,331,337,359,383,389,401,409,421,
             431,443,449,457)


def ratio(p, odd):
    return (p,p-1) if odd else (p+1,p)


def compatible(support):
    return all((q+1)%p for j,q in enumerate(support) for p in support[:j])


def maximum(allowed, width, odd):
    first = []
    for p in allowed:
        if all((p+1)%q for q in first):
            first.append(p)
        if len(first)==width:
            break
    assert len(first)==width
    best = [prod(ratio(p,odd)[0] for p in first), prod(ratio(p,odd)[1] for p in first), first]
    def visit(rest,chosen,num,den):
        k = width-len(chosen)
        tail = rest[:k]
        if len(tail)<k:
            # Here all primes below the finite support cap were supplied.
            # A separate uncapped run checks that the prime table never ends.
            if allowed[-1]==P[-1]:
                raise AssertionError('extend prime table')
            return
        top = num*prod(ratio(p,odd)[0] for p in tail)
        bot = den*prod(ratio(p,odd)[1] for p in tail)
        if top*best[1] <= bot*best[0]:
            return
        if compatible(tail):
            best[:] = [top,bot,chosen+tail]
            return
        q,more = rest[0],rest[1:]
        a,b = ratio(q,odd)
        visit([p for p in more if (p+1)%q],chosen+[q],num*a,den*b)
        visit(more,chosen,num,den)
    visit(allowed,[],1,1)
    return best


def seed_interval():
    seed = MANDATORY[:8]
    ds=sorted(prod(s) for s in product(*[(1,p) for p in seed]))[:-1]
    T=gap=0
    bits=1
    for d in ds:
        if T<1000:
            bits |= bits<<d
        else:
            assert d<=T-2*46+1
        gap=max(gap,d-T)
        T+=d
        if T-d<1000<=T:
            assert all((bits>>j)&1 for j in range(46,T-46+1))
    b=prod(seed)
    assert (b,T,gap)==(24170110349,14050484851,6)
    assert 6*max(2179,1109**2)<=T-2*46+1
    # Largest of at least 38 primes >=7 is at least the 38th such prime.
    assert (T-46)*(P[37]-1)>=2*b
    return b,T


def factors(v):
    out=[]
    for d in range(2,isqrt(v)+1):
        if v%d==0:
            out.append(d)
            while v%d==0:v//=d
    if v>1:out.append(v)
    return out


def census(forced):
    fixed = {r for p in forced for r in factors(p+1) if r%2}
    candidates = [p for p in P if p<=1109 and p not in forced
                  and all((max(q,p)+1)%min(q,p) for q in forced)]
    counts = Counter()
    def extend(rem,k,rad,den,chosen):
        if k==0:
            if rad<=2*den:return
            counts['abundancy']+=1
            if rad%8!=7:return
            counts['mod 8']+=1
            if any(pow(-rad,(r-1)//2,r)!=1 for r in fixed):return
            counts['fixed characters']+=1
            extra = {r for p in chosen for r in factors(p+1) if r%2}
            if any(pow(-rad,(r-1)//2,r)!=1 for r in extra):return
            counts['survivors']+=1
            return
        for i,p in enumerate(rem):
            cheapest=rem[i:i+k]
            if len(cheapest)<k or rad*prod(cheapest)<=2*den*prod(q-1 for q in cheapest):
                break
            extend([q for q in rem[i+1:] if (q+1)%p],k-1,rad*p,den*(p-1),chosen+(p,))
    extend(candidates,12,prod(forced),prod(p-1 for p in forced),())
    assert counts == Counter({'abundancy':7398,'mod 8':1844,'fixed characters':15})
    return counts


def check():
    seed_interval()
    for width,odd,count,cap,prime_max,exponent in (
            (61,False,42,2180,2179,1),(38,True,26,1113,1109,81)):
        top,bot,support=maximum(P,width-1,odd)
        assert top<2*bot
        assert ((2*bot if odd else top)-1)//(2*bot-top)==cap
        assert not any(prime_max<p<=cap for p in P)
        ctrl=support+[prime_max]
        n=prod(ctrl)**exponent
        s=prod((p**(exponent+1)-1)//(p-1) for p in ctrl)
        assert len(set(ctrl))==width and gcd(n,s)==1 and s>2*n
        forced=MANDATORY[:count]
        for p in forced:
            a,b,_=maximum([q for q in P if q<=cap and q!=p],width,odd)
            assert a<=2*b
        m=prod(forced);sigma=prod(p+1 for p in forced)
        bits=1
        for d in [1,*forced]:
            if d<46:bits |= bits<<d
        possible=[e for e in range(2,46,4) if gcd(e//2,m*sigma)==1 and not (bits>>e)&1]
        assert possible==[2]
        print('width',width,'max prime',prime_max,'positive common exponent',exponent,
              'forced primes',count,'small excess alternatives',possible)
        if not odd:
            inverse_modulus=sigma*2**18
            residue=(-pow(m,-1,inverse_modulus))%inverse_modulus
            assert residue>prime_max**19
            print('smallest possible tail residue',residue,'upper bound',prime_max**19)
        else:
            print('38-prime support filters',dict(census(forced)))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    check()
