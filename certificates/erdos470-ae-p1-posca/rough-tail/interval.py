# For odd deficient m: prime-case interval I=(S/(D+1), m/D), length m/(D(D+1)). Count integers in I, primes in I.
import sys
from spf import SPF
from fractions import Fraction
LIM=int(sys.argv[1]); P=SPF(2*LIM+10)
n=0; with_int=0; with_prime=0; rows=[]
maxratio=Fraction(0); arg=None
for m in range(1,LIM+1,2):
    S=P.sigma(m)
    if S>=2*m: continue
    T=S-m; D=2*m-S; n+=1
    lo=Fraction(S,D+1); hi=Fraction(m,D)
    ints=[q for q in range(int(lo)+1, int(hi)+2) if lo<q<hi]
    pr=[q for q in ints if P.isprime(q)]
    if ints: with_int+=1
    if pr: with_prime+=1
    r=Fraction(m,D*D)
    if r>maxratio: maxratio=r; arg=m
    if ints and len(rows)<40: rows.append((m,S,T,D,[int(lo*100)/100],[int(hi*100)/100],ints,pr))
    if len(ints)>0 and len(rows)>=40 and pr: rows.append((m,ints,pr))
print('odd deficient m<=',LIM,':',n,' interval contains an integer:',with_int,' contains a prime:',with_prime)
print('max m/D^2',float(maxratio),'at m',arg)
for r in rows: print(r)
