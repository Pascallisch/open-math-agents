"""Count seven-prime supports remaining after the certified largest-prime bound."""
from bisect import bisect_right
from fractions import Fraction
from math import isqrt,prod
from pathlib import Path
import json

root=Path(__file__).resolve().parent
claim=json.loads((root/'prefix-cores.json').read_text())
global_bound=Fraction(claim['claimed_q_strict'])
last=(global_bound.numerator-1)//global_bound.denominator
sieve=bytearray(b'\1')*(last+1)
sieve[:2]=b'\0\0'
for p in range(2,isqrt(last)+1):
    if sieve[p]:
        sieve[p*p::p]=bytes((last-p*p)//p+1)
primes=[p for p in range(3,last+1) if sieve[p] and p not in (5,7,13)]
no_eleven=(3,17,19,23,29,31,37)
assert prod(no_eleven)<2*prod(p-1 for p in no_eleven)
rows=[]
def collect(prefix,first,top,bottom):
    remaining=7-len(prefix)
    if remaining==1:
        if 11 not in prefix:
            return
        if top>=2*bottom:
            assert prefix==(3,11,17,19,23,29)
            bound=last
        else:
            bound=min(last,(2*bottom-1)//(2*bottom-top))
        stop=bisect_right(primes,bound)
        if first<stop:
            rows.append((prefix,primes[first],primes[stop-1],stop-first))
        return
    for i in range(first,len(primes)-remaining+1):
        small=primes[i:i+remaining]
        if top*prod(small)<=2*bottom*prod(p-1 for p in small):
            break
        q=primes[i]
        collect(prefix+(q,),i+1,top*q,bottom*(q-1))
collect((),0,1,1)
r=sum(n for _,_,_,n in rows)
print('six-prime prefixes',len(rows),'possible seven-prime supports',r)
print('exceptional prefix',rows[0])
assert rows[0][0]==(3,11,17,19,23,29)
print('other prefixes',len(rows)-1,'other supports',r-rows[0][3])
(root/'support-ranges.tsv').write_text('six_primes\tfirst_q\tlast_q\tprime_count\n'+''.join(','.join(map(str,ps))+f'\t{lo}\t{hi}\t{n}\n' for ps,lo,hi,n in rows))
