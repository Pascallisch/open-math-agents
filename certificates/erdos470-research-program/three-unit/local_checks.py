"""Local algebra, character periods, and the first two ternary constraints."""
from itertools import product
from math import gcd, isqrt, lcm, prod


def factor(n):
    out={}
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            out[p]=out.get(p,0)+1
            n//=p
    if n>1: out[n]=1
    return out


def val(n,p):
    assert n>0
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e


def geometric_pair(t,n,d):
    # Power and sum of n terms, including at nonunits.
    a,s=1,0
    for _ in range(n):
        a,s=a*t%d,(s+a)%d
    return a,s


def period_checks():
    tested=0
    for d in list(range(2,90))+[132,264]:
        m=lcm(d,*(p-1 for p in factor(d)))
        for t in range(1,d):
            if gcd(t,d)!=1: continue
            assert geometric_pair(t,m,d)==(1,0)
            assert geometric_pair(t,m-1,d)[1]==-pow(t,-1,d)%d
            tested+=1
        # Test maximality as well as the direct annihilation.
        for p in factor(m):
            assert any(geometric_pair(t,m//p,d)[1]!=0 for t in range(1,d) if gcd(t,d)==1)
    return tested


def ternary_checks():
    tests=0
    for q in (7,11,13,19,23,31,37,59):
        for j in range(1,6):
            e=3**j-1
            block=(q**(e+1)-1)//(q-1)
            expected=j if q%3==1 else 0
            assert val(block,3)==expected and (block//3**expected)%3==1
    for k in (1,2,3):
        d=3**k
        # Composite q,r are also valid controls for these polynomial identities.
        for r_tick in (1,2,3,6,9):
            r=1+d*r_tick
            A=(r*r+r+1)//3
            for z in product((1,2,3,4),repeat=3):
                qs=[d*i-1 for i in z]
                es=(2,8,26)
                ys=[q**e for q,e in zip(qs,es)]
                bs=[(q**(e+1)-1)//(q-1) for q,e in zip(qs,es)]
                F=2*A*prod(bs)-1-r*r*prod(ys)
                assert (F+(r-1)**2//3)%(d*d)==0
                if r_tick%3==0:
                    assert F%(d*d)==0
                    c=sum(i%3!=0 for i in z)
                    assert (2*(F//(d*d))-c-sum(z)**2)%3==0
                tests+=1
    return tests


def square_excess_checks():
    assert 5+45==50 and 225+135+75+15==450
    assert all(675%d==0 for d in (5,45,225,135,75,15))
    prime_list=[p for p in range(3,1500,2) if all(p%j for j in range(2,isqrt(p)+1))]
    tested=0
    for p in prime_list:
        if p%8 not in (3,5): continue
        bad=[q for q in factor((p*p+1)//2) if q%8==5]
        assert bad and all(pow(-p,(q-1)//2,q)==q-1 for q in bad)
        for a in range(1,28,2):
            block=(p**(a+1)-1)//(p-1)
            for m in (1,3,5,7,9,15):
                for s in (1,3,5,7,15):
                    if gcd(p,m)>1: continue
                    if val(2*(p**a*m*m+s*s),2)==val(block,2):
                        assert a%8==3
                        for q in bad:
                            assert block%q==0
                            assert val(p**a*m*m+s*s,q)==2*min(val(m,q),val(s,q))
                    tested+=1
    return tested


if __name__=='__main__':
    print('unit classes in geometric periods',period_checks())
    print('ternary product expansions',ternary_checks())
    print('singleton-prime norm comparisons',square_excess_checks())
