"""Check the coverage of the two full-search ledgers."""
from csv import DictReader
from math import gcd,isqrt
from pathlib import Path
from collections import Counter
A=21_685_120
B=21_686_049
P=Path(__file__).resolve().parent

def read(name):
    rows={}
    for record in DictReader((P/name).read_text().splitlines(),delimiter='\t'):
        r={k:int(v) for k,v in record.items()};p=r.pop('p')
        assert p not in rows and min(r.values())>=0
        rows[p]=r
    return rows

def main():
    assert 3**6*7*11*19*61==3*B
    assert sum(3**i for i in range(7))*8*12*20*62==6*A
    assert A*100001**4<B*100000**4
    ps={p for p in range(7,100001,6) if B*p>A*(p+1) and A*(p+1)**4>B*p**4
        and gcd(B*p,A*(p+1))==1 and all(p%t for t in range(2,isqrt(p)+1))}
    product=read('product-search.tsv');sums=read('sum-search.tsv')
    assert set(product)==set(sums)==ps and len(ps)==2215
    left=Counter();right=Counter()
    for p in ps:
        x,y=product[p],sums[p];z=A*(p+1);c=B*p;g=c-z
        assert x['lower_q']==y['lower_q']==max(p,z//g)+1
        q=y['upper_q']
        assert z*(q+1)**3>c*q**3 and z*(q+2)**3<=c*(q+1)**3
        assert x['upper_q']>=q
        assert x['compatible_q']==y['compatible_q']
        left+=x;right+=y
    print('all',len(ps),'eligible p; matched coprime (p,q) pairs',left['compatible_q'])
    for name,data in [('products',left),('sums',right)]:
        print(name,*[(k,data[k]) for k in ['factorizations','divisors','direct_r','sum_discriminants','product_discriminants']])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
