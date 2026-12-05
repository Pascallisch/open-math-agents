"""Two fresh powers, exact low shift, no exponent cutoff. Dir. independent solver."""
from math import gcd, isqrt, prod
from collections import Counter
from hashlib import sha256
from itertools import product

Z=3**2*7**4; S0=13*2801
BLOCKS=((23,4),(43,4),(67,4),(79,4),(83,2),(89,2),(101,2),(103,4),(107,4),(127,4),(131,2),(139,4))

def sigpow(p,a):return (p**(a+1)-1)//(p-1)

def first_bound(X,S):
    d=X-S
    assert d>0
    p=(X+isqrt(X*S))//d
    if d*p*p-2*X*p+X>=0:p-=1
    return p

def is_power(u,q):
    if u<q*q:return 0
    h=0
    while u%q==0:u//=q;h+=1
    return h if u==1 and h>=2 and h%2==0 else 0

def one_inverse(Xa,Sa,q,E):
    num=Sa+(q-1)*E
    if num%(q*q):return 0
    C=Xa-Sa
    den=Sa-(q-1)*C
    if den<=0:return 0
    u,r=divmod(num,den)
    return is_power(u,q) if not r else 0

def for_p(X,S,p,E,stats):
    # X=2T. For analytic coefficient controls X need not be twice a core.
    C=X*(p-1)-S*p
    assert C!=0
    Q=(S*p+C-1)//C if C>0 else None
    plateau_unit=S*p-(Q-1)*C if Q else None
    p2=p*p; Pa=p2; a=2
    while True:
        da=C*Pa+S  # (p-1) times the intermediate deficiency
        if da<=0:break
        if C>0 and Pa*plateau_unit>=S*Q:
            q=Q
            stats['plateau p cases']+=1
            if q>p and q%2 and gcd(X,q)==1:
                A=S*p*q; U=X*(p-1)*(q-1); K=A-U
                if K>0:
                    R=E*p*q*(p-1)*(q-1)
                    H=A*U+K*R
                    x=p*Pa
                    while K*x-A<=H:
                        L=K*x-A
                        stats['plateau exponents']+=1
                        if L>0 and H%L==0 and (H//L+A)%K==0:
                            y=(H//L+A)//K
                            b1=0
                            while y>1 and y%q==0:y//=q;b1+=1
                            if y==1 and b1>=3 and b1%2==1:
                                yield p,a,q,b1-1
                        a+=2;x*=p2
            break
        stats['early exponents']+=1
        Sa=S*(p*Pa-1)//(p-1); Da=da//(p-1)
        q=Sa//Da+1
        if q>p and q%2 and gcd(X,q)==1:
            stats['early integer second bases']+=1
            if (Sa-E)%q==0:
                stats['early first divisibility']+=1
                b=one_inverse(X*Pa,Sa,q,E)
                if b:yield p,a,q,b
        Pa*=p2;a+=2

def control():
    for p,a,q,b,expected in [(11,2,17,2,1),(11,2,2003,2,-1),(11,4,43,2,1)]:
        n=p**a*q**b;s=sigpow(p,a)*sigpow(q,b)
        if gcd(s,n)!=1: continue
        S=pow(s,-1,n);X=(S*s-1)//n
        assert S>1 and X>S and gcd(X,p*q)==1
        assert (X*(p-1)-S*p)*expected>0
        assert p<=first_bound(X,S) and (p,a,q,b) in list(for_p(X,S,p,1,Counter()))
        A=S*p*q;U=X*(p-1)*(q-1);K=A-U;R=p*q*(p-1)*(q-1)
        assert K>0 and (K*p**(a+1)-A)*(K*q**(b+1)-A)==A*U+K*R
    # Check both branches of the strict plateau proof on actual integer parameters.
    for X,S,p in [(100,91,23),(108,95,17),(40,35,13),(120,115,29)]:
        C=X*(p-1)-S*p
        if C>0:
            q=(S*p+C-1)//C
            for a in range(2,20,2):
                y=C*p**a+S
                plateau=p**a*(S*p-(q-1)*C)>=S*q
                assert plateau==(S*(p**(a+1)-1)//y+1==q)

def main():
    control()
    cores=[]
    for mask in range(1<<len(BLOCKS)):
        ks=[(p,a) for j,(p,a) in enumerate(BLOCKS) if mask>>j&1]
        T=Z*prod(p**a for p,a in ks);S=S0*prod(sigpow(p,a) for p,a in ks)
        assert S<2*T
        cores.append((T,S,first_bound(2*T,S)))
    max_p=max(t[2] for t in cores)
    primes=[p for p in range(11,max_p+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
    stats=Counter();hits=[];digest=sha256()
    for mask,(T,S,pmax) in enumerate(cores):
        for p in primes:
            if p>pmax:break
            if T%p==0:continue
            stats['first fresh primes']+=1
            digest.update(f'{mask},{p}\n'.encode())
            for p,a,q,b in for_p(2*T,S,p,5,stats):
                # Even a composite q that passes exact arithmetic is returned for audit.
                assert S*sigpow(p,a)*sigpow(q,b)-2*T*p**a*q**b==5
                hits.append((mask,p,a,q,b))
    print('cores',len(cores),'largest first-prime ceiling',max_p,'first-support SHA256',digest.hexdigest())
    print('counts',dict(sorted(stats.items())))
    print('exact prime-or-composite second-base hits',hits)
    assert not hits

if __name__=='__main__':main()
