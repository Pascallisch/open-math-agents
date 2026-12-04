"""Check the mixed-layer/remaining-column criterion against actual divisor subsets."""
from math import gcd, isqrt

def divisors(n):
    return sorted({d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)})

def subset_bits(coins):
    bits=1
    for c in coins: bits |= bits<<c
    return bits

def middle(bits,total,g):
    length=total-2*g+1
    return length>0 and ((bits>>g)&((1<<length)-1)) == (1<<length)-1

def verify():
    checked=joined=0
    for H in (15,21,35,45,63,105,135,165,195,225,315):
        ds=divisors(H)[:-1]
        for L in range(1,36,2):
            if gcd(H,L)!=1:continue
            ls=divisors(L)
            cols=[H*d for d in ls[:-1]]
            rows=[d*b for d in ds for b in ls]
            assert sorted(rows+cols)==divisors(H*L)[:-1]
            W=sum(rows); bits=subset_bits(rows)
            for g in range(1,min(65,W//2+1)):
                if not middle(bits,W,g):continue
                prefix=0
                if any(d-sum(u for u in ls if u<d)>(W-2*g+1)//H for d in ls[:-1]):continue
                joined+=bool(cols)
                for weight in cols:
                    assert weight<=W+prefix-2*g+1
                    prefix+=weight
                assert middle(subset_bits(rows+cols),W+prefix,g)
                checked+=1
    assert checked and joined
    print('true central interval and add-back checks',checked,'with omitted columns',joined)
    # r=2^48 is the least admissible endpoint. The comparisons are monotone
    # in r for r>=2^48 by the displayed powers in the proof.
    r=1<<48
    assert 7**4<2*6**4 and 700*100<18*4096 and 700*100<isqrt(r)
    assert 1+1+r//4096<=r//2048
    assert 48*100*2048>10000*4+(10000*2048)//3+10000
    assert (2*r)//5-2>=r//3+2
    print('explicit cutoff and sparse-shell margins passed')

if __name__=='__main__':
    verify()
