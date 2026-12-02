"""Reconcile exact fifth-prime coverage and both bounds on the size of n."""
import ast
from math import gcd,isqrt
from pathlib import Path
import re
P=Path(__file__).resolve().parent
A=21_685_120
B=21_686_049
LOWER=24_700
UPPER=45_000

def records(file,pattern):
    rows={}
    for line in (P/file).read_text().splitlines():
        m=re.fullmatch(pattern,line)
        p=int(m[1])
        assert p not in rows
        rows[p]=ast.literal_eval(m[2])
    return rows

def run():
    eligible={p for p in range(23371,93320,6)
              if all(p%j for j in range(2,isqrt(p)+1)) and gcd(B*p,A*(p+1))==1
              and A*(p+1)**4>B*p**4}
    assert len(eligible)==2215
    one=records('products.txt',r'complete p (\d+) q interval \d+ \d+ (\{.*\})')
    two=records('sums.txt',r'verified (\d+) q interval \d+ \d+ (\{.*\})')
    assert set(one)==set(two)=={p for p in eligible if LOWER<=p<UPPER}
    assert all(one[p]['coprime']==two[p]['pq'] for p in one)
    older=set()
    for line in (P/'earlier-bands.txt').read_text().splitlines():
        m=re.match(r'fifth interval (\d+) (\d+) primes (\d+) ',line)
        l,u,k=map(int,m.groups())
        v={p for p in eligible if l<=p<=u}
        assert len(v)==k and not v&older
        older.update(v)
    assert older=={p for p in eligible if p>=UPPER}
    remain=sorted(eligible-set(one)-older)
    p=remain[-1];z=A*(p+1);d=B*p-z
    lower=3*B*p*(3*z)**3//d**3
    assert p<4*A//(B-A)
    print('initial',len(eligible),'earlier',len(older),'new paired',len(one),'common coprime (p,q)',sum(one[p]['coprime'] for p in one))
    print('remaining',len(remain),'maximum',p,'n greater than',lower)
    print('remaining first tail primes',*remain)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
