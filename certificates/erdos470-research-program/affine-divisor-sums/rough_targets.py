"""Select deficient odd (h,p) with an abundant power and a positive limiting interval gap."""
from math import isqrt
from fractions import Fraction
from collections import Counter

def divisors(n):
    left=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted({*left,*(n//d for d in left)})

def possible(h,p,ds,S):
    # Work at the first height where all upper shapes are present.
    c=min(h,p); power=1; levels=[1]
    while c*power<=h:
        power*=p;levels.append(power)
    weights=sorted(d*x for d in ds for x in levels if d*x<h*power)
    low=(S+(p-1)*sum(w for w in weights if w<c*power))
    prior=0
    for w in weights:
        if w>=c*power:
            if (p-1)*(w-prior)>low:return True
            prior+=w
    return False

def main():
    counter=Counter(); odd_candidates=[]
    B=220000
    sums=[1]*(B+1)
    for d in range(3,B+1,2):
        for j in range(d,B+1,2*d):sums[j]+=d
    primes=[p for p in range(3,302,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
    for h in range(3,B+1,2):
        S=sums[h];deficit=2*h-S
        if deficit<=0: continue
        ds=None
        for p in primes:
            if p*deficit>=2*h:break
            if not h%p:continue
            counter['saturating deficient pairs']+=1
            if ds is None:ds=divisors(h)
            if possible(h,p,ds,S):
                counter['positive real gaps']+=1
                if len(odd_candidates)<15:odd_candidates.append((h,p,S,deficit))
    print('All odd 3<=h<=220000, odd fresh primes 3..301, h deficient and some hp^a abundant.')
    print(dict(counter),'first examples',odd_candidates)
if __name__=='__main__':main()
