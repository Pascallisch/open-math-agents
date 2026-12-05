"""True-divisor two-layer check of exact first omitted 210-multiples."""
from math import gcd,isqrt
from functools import cache

# No external dependencies.

H=906465
DVS=sorted({u for j in range(1,isqrt(H)+1) if H%j==0 for u in (j,H//j)})
M=sum(DVS);S=M-H;g=210

def merge(I):
    J=[]
    for a,b in sorted(I):
        if J and a<=J[-1][1]+1:J[-1]=(J[-1][0],max(b,J[-1][1]))
        else:J.append((a,b))
    return J

P=[(0,0)]
for d in DVS[:-1]:P=merge(P+[(a+d,b+d) for a,b in P])
Y=merge(P+[(a+H,b+H) for a,b in P])

def first(q,k,cap,admissible=False):
    # Partition residues with the same exact Y-layer options and bound quotient.
    vcap=cap//q
    if k==1:
        prev=P
    elif k==2:
        prev=merge([(q*j+a,min(vcap,q*j+b)) for l,r in P
                    for j in range(l,min(r,vcap//q)+1) for a,b in Y if q*j+a<=vcap])
    else:raise AssertionError('only two finite direct test levels needed')
    B=M//q
    cuts={0,q,cap%q+1}
    for j in range(B+1):
        for a,b in Y:
            cuts.add(max(0,min(q,a-q*j)))
            cuts.add(max(0,min(q,b+1-q*j)))
    pts=sorted(cuts);best=None
    for l,r in zip(pts,pts[1:]):
        top=(cap-l)//q
        options=tuple(j for j in range(B+1) if any(a<=l+q*j<=b for a,b in Y))
        @cache
        def gaps(options,top):
            usable=merge([(a+j,min(top,b+j)) for j in options for a,b in prev if a+j<=top])
            left=0;out=[]
            for a,b in usable:
                if left<a:out.append((left,a-1))
                left=b+1
            if left<=top:out.append((left,top))
            return out
        for c in range(l,min(r,l+g)):
            # c is the least digit in the cut interval of its residue mod g.
            inverse=pow(q,-1,g)
            rem=(-c*inverse)%g
            for a,b in gaps(options,top):
                v=a+(rem-a)%g
                if v>b:continue
                x=q*v+c
                if admissible:
                    assert gcd(q,42)==1
                    # All digits congruent to c in this cut interval have the
                    # same options, cap quotient, and permissible v mod 210.
                    # Within one such class, increasing v by 210 costs more
                    # than exhausting all digits since r-l≤q. Try v first.
                    extra=(r-1-c)//g
                    hit=None
                    for j in range(min(42,(b-v)//g+1)):
                        for i in range(min(42,extra+1)):
                            u=x//g+j*q+i
                            if gcd(u,42)==1:
                                hit=g*u;break
                        if hit is not None:break
                    if hit is None:continue
                    x=hit
                assert x<=cap and x%g==0 and x>0
                best=x if best is None else min(best,x)
                break
    return best

if __name__=='__main__':
    previous={786887:(None,8762768243460),786941:(None,619345507830),
              786959:(None,1332670209780),786971:(619261184220,619261184220)}
    common=[]
    for q,(exp1,exp2) in previous.items():
        assert H%q and not any(q%p==0 for p in range(2,isqrt(q)+1))
        s1=M+q*S
        s2=M+q*s1
        lo1=first(q,1,s1)
        assert exp2<min(H*q*q,q**3,s2//2)
        lo2=first(q,2,exp2)
        assert exp1==lo1 and exp2==lo2
        boundary=lo1 if lo1 is not None else (s1//g+1)*g
        common.append(boundary)
        print(q,'S1',s1,'height-one first (if any)',lo1,
              'height >=2 exact first',lo2,'all-height floor',boundary)
    assert min(common)==619261184220
    assert S%210==105
    prime_min=786803
    print('all over-cap primes common floor:',((M+prime_min*S)//210+1)*210)

    beyond={786979:67012680,786983:619334491860,787021:13498800,
            787043:3148110,787051:13499220,787057:11138190,
            787067:12593070,787069:12593070,787079:11138400}
    assert 786977==173*4549
    assert (S//g+1)*g==787080
    qs=[q for q in range(S+1,787081) if q%2 and all(q%i for i in range(2,isqrt(q)+1))]
    assert qs==list(beyond)
    for q in qs:
        s1=M+q*S
        assert s1<min(q*q,H*q)
        gap=first(q,1,s1)
        assert gap==beyond[q]
        print('beyond',q,'exact every-height first gap',gap)

    print("Actual-admissible residue floors:")
    B=10**14
    high={786887:54582987367650,786941:619345507830,786959:8764309656690,786971:1332753488850}
    common=[]
    for q in previous:
        s1=M+q*S
        assert B<min(q*q*H,q**3)
        a,b=first(q,1,s1,True),first(q,2,B,True)
        assert a is None and b==high[q] and b>=s1 and gcd(b//g,42)==1
        u=s1//g+1
        while gcd(u,42)!=1:u+=1
        common.append(g*u)
        print("unsafe",q,a,b,"every-height necessary E bound",g*u)
    assert min(common)==619262090790
    u=(M+786803*S)//g+1
    while gcd(u,42)!=1:u+=1
    assert g*u==619195984890
    expected={786979:619334492910,786983:619337640390,787021:55210890,
              787043:12592650,787051:619320319590,787057:67019190,
              787067:59029950,787069:68474910,787079:619398235050,
              787091:11138610,787099:619360451430,787123:12593910,
              787139:3148530,787153:3148530,787181:3148530,787187:1693650,
              787207:1693650,787217:787290,787243:1693650,787261:1693650,
              787277:1693650,787289:1693650}
    seen=set()
    assert ((S//g+2)*g)==787290 and gcd(787290//g,42)==1
    for q in range(S+1,787291):
        if not q%2 or any(q%i==0 for i in range(2,isqrt(q)+1)):continue
        s1=M+q*S
        assert s1<min(q*q,H*q)
        gap=first(q,1,s1,True)
        assert (gap is None)==(q in (786979,786983))
        if gap is None:
            assert B<min(q*q*H,q**3)
            hi=first(q,2,B,True)
        else:hi=gap
        assert hi==expected[q] and gcd(hi//g,42)==1
        seen.add(q)
        print("beyond-admissible",q,gap,hi)
    assert seen==set(expected)
