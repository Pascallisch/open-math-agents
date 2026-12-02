"""List possible Euler primes for odd 3-free excess-four searches."""
from math import isqrt
from sys import argv

def factors_up_to(bound):
    smallest=list(range(bound+1))
    for p in range(2,isqrt(bound)+1):
        if smallest[p]!=p:continue
        for k in range(p*p,bound+1,p):
            if smallest[k]==k:smallest[k]=p
    return smallest

def main():
    bound=int(argv[1]) if len(argv)>1 else 100000
    if not 3<=bound<=10**7:raise ValueError('use a bound between three and ten million')
    spf=factors_up_to(bound)
    counts=[0,0,0]
    for p in range(13,bound+1,12):
        if spf[p]!=p:continue
        counts[0]+=1
        counts[1]+=p%48 in {1,13}
        odd=(p+1)//2
        valid=True
        while odd>1:
            r=spf[odd]
            symbol_positive=r%8 in {1,7}
            assert symbol_positive==(pow(2,(r-1)//2,r)==1)
            if not symbol_positive:valid=False;break
            while odd%r==0:odd//=r
        if valid:
            counts[2]+=1;assert p%48 in {1,13}
    allowed=set()
    for r in (1,13):
        for b in range(1,16,2):
            F=sum(pow(r,j,8) for j in range(b)) % 8
            G=(pow(r,b,16)+1)//2
            if F in (1,3) and G in (1,7):allowed.add((r,(2*b-1)%16))
    assert allowed=={(1,1),(1,5),(13,1)}
    print('joint (P mod 48, Euler exponent mod 16)',sorted(allowed))
    print('bound',bound,'P=1 mod12',counts[0],'P=1,13 mod48',counts[1],
          'every odd prime of P+1 allows 2 as a square',counts[2])
if __name__=='__main__':main()
