"""Check each lower floor by scanning t directly and testing the required power class."""
from math import gcd,prod

def verify(ps,ceiling):
    r=10-len(ps);h=prod(ps);s=prod(p+1 for p in ps)
    u=2**(r-1)*s
    M=27*2**r*h*s
    C=6*h-5*u
    g=gcd(C,M);N=M//g
    inv=pow(C//g,-1,N)
    allowed={};x=25%N
    while x not in allowed:
        allowed[x]=len(allowed)+1;x=x*25%N
    # v5(M)=1 throughout these two prefixes, so the cycle starts at a=1.
    assert x==25%N
    count=0
    for t in range(13,ceiling+1,24):
        if gcd(t,M)!=1:continue
        count+=1
        b=30*h+u*(3*h-25-t)
        if b%g:continue
        target=(b//g)*inv*pow(t,-1,N)%N
        if target in allowed:
            assert t==ceiling
            print('support',ps,'first t',t,'power phase',allowed[target],
                  'coprime parameters tested',count,'distinct power residues',len(allowed),flush=True)
            return
    raise AssertionError('claimed first admissible parameter was absent')

if __name__=='__main__':
    verify((13,19,31),1248973)
    verify((13,19,43),1491493)
