"""Independent arithmetic checks of the Thing 2 inverse and director composition."""
from math import gcd

sigma=[0]*666
for d in range(1,len(sigma)):
    for n in range(d,len(sigma),d):
        sigma[n]+=d

controls=0
extremal_repeat=0
for m in range(3,len(sigma),2):
    s=sigma[m]
    for t in (3,7,11,17,23,31,47,71):
        if gcd(m,t)!=1: continue
        w=1
        G=1
        deficit=2*m-s
        for f in range(1,9):
            w*=t
            G+=w
            e=s*G-2*m*w
            if e<=0: continue
            c=2*m-deficit*t
            fact=s+(t-1)*e
            assert c>0 and c%t and (s-e)%t==0
            assert divmod(fact,w)==(c,0) and fact%(w*t)!=0
            if deficit>0 and t>e:
                if f==1:
                    assert divmod(2*m-e,deficit)==(t+1,0)
                else:
                    assert 2*m//deficit==t
                    extremal_repeat+=1
            controls+=1
print(controls,'independent planted valuations;',extremal_repeat,'deficient repeat floor inversions')

# Synthetic identities only: s here is not asserted to equal sigma(m).
# These exercise the repeated t>E clause that the small literal sieve did not reach.
planted=0
for t in (7,11,13,17,19,23,31,47,71):
    w=1
    G=1
    for f in range(2,9):
        w=t**f
        G=(w-1)//(t-1)
        E=6
        c=4
        d=c*G-E
        m=(d*t+c)//2
        s=2*m-d
        assert m%2==1 and s>0 and gcd(m,t)==1
        assert 2*m//d==t
        assert s*(G+w)-2*m*w==E
        assert s+(t-1)*E==c*w and c%t!=0
        planted+=1
print(planted,'synthetic repeated terminal floor and valuation controls')
