"""Positive and negative checks for the excess-four final prime-power formula."""
from math import gcd, isqrt

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def main():
    # Independent divisor sums, without a multiplicativity formula.
    for n,m,q,b in [(70,10,7,1),(88,11,2,3)]:
        assert m*q**b==n and gcd(m,q)==1 and sum(divisors(n))==2*n+4
        s=sum(divisors(m));d=2*m-s
        assert 0<d and s>4
        candidate=(s-4)//d if b==1 else s//d+1
        assert candidate==q
        print('positive control',n,'prefix',m,'last base',q,'exponent',b)

    # Compare all terminal survivors with exact direct factor-block arithmetic
    # on a small exhaustive grid containing 70 and 88. Ordering/oddness is
    # deliberately not imposed on these checks of the terminal solver alone.
    count=0;hits=[]
    for m in range(3,401):
        s=sum(divisors(m));d=2*m-s
        if d<=0 or s<=4:continue
        for q in range(2,102):
            if not prime(q) or gcd(q,m)>1:continue
            for b in range(1,7):
                count+=1
                direct=s*sum(q**i for i in range(b+1))==2*m*q**b+4
                candidate=(s-4)//d if b==1 else s//d+1
                if direct:
                    assert candidate==q
                    assert (s-4)%q==0
                    hits.append((m,q,b))
    assert (10,7,1) in hits and (11,2,3) in hits
    print('coprime prime-power extensions',count,'exact hits',len(hits))

if __name__=='__main__':main()
