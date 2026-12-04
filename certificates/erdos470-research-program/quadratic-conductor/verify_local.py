"""Independent least-factor sieve and direct congruence check at reduced outputs."""
from math import gcd

LIMIT = 500_000

def least_table(n):
    least = list(range(n+1))
    for p in range(2,n+1):
        if least[p]!=p:continue
        for t in range(p*p,n+1,p):
            if least[t]==t:least[t]=p
    return least

def decompose(n,least):
    while n>1:
        p=least[n]
        power=1
        while n%p==0:
            power*=p
            n//=p
        yield p,power

def check():
    least=least_table(2_000_000)
    total=reduced=internal=0
    for n in range(3,LIMIT+1,2):
        sigma=1
        for p,power in decompose(n,least):
            sigma*=((p*power)-1)//(p-1)
        if sigma<=2*n:continue
        total+=1
        e=sigma-2*n
        g=gcd(2*n,e)
        a,b=(2*n)//g,e//g
        for p,_ in decompose(sigma//g,least):
            if p==2:continue
            assert (a*a+a*b)%p==0 and a%p and pow((-a*b)%p,(p-1)//2,p)==1
            reduced+=1
        for p,_ in decompose(sigma,least):
            if p==2:continue
            t=a*b
            exponent=0
            while t%p==0:
                t//=p
                exponent+=1
            if exponent%2 or pow(-t,(p-1)//2,p)!=1:
                assert g%p==0 and (sigma//g)%p
                internal+=1
    assert (total,reduced,internal)==(1015,1697,1045)
    print('Independent factorization replay:',total,'abundant integers,',reduced,
          'split reduced outputs,',internal,'nonsplit internal occurrences.')

if __name__=='__main__':
    check()
