"""Verified divisor sums, classes and exact local controls in discriminant -56."""
from collections import Counter
from math import gcd,prod
from pathlib import Path
from runpy import run_path
import json
from sympy import factorint,isprime

root=Path(__file__).resolve().parent
math=run_path(str(root/'odd-class.py'))
controls=[
 ('four-base',[(3,16),(5,10),(17,6),(19,4)]),
 ('twelfth-power',[(3,16),(5,10),(17,6),(29,10),(227,4),(3989,2)]),
 ('strict',[(3,12),(5,10),(17,6),(293,2),(2309,2),(25997,2),(93407,2),(102101,2),(275183,2)])]
def check(name,f):
    n=prod(p**a for p,a in f)
    assert all(isprime(p) and a%2==0 for p,a in f)
    S=1;fact=Counter();deltas=[]
    for p,a in f:
        block=(p**(a+1)-1)//(p-1)
        S*=block
        fact.update(dict(factorint(block)))
    assert prod(p**a for p,a in fact.items())==S
    assert gcd(42*n,S)==1 and (S-2*n-7)%56==0 and S>2*n
    for p,a in f:
        base=(p**(a+1)-1)//(p-1)
        deltas.append(2*(n//p)-S//base*(base-p**a))
    c=math['classes'](7,fact)
    assert c=={0}
    roots=all(pow((-7*pow(2*n,-1,p))%p,(p-1)//gcd(12,p-1),p)==1 for p in fact)
    if name=='twelfth-power':assert roots
    if name=='strict':assert min(deltas)>0
    print(name,'digits',len(str(n)),'sigma classes',sorted(c),'strict primitivity',min(deltas)>0,'twelfth power congruence',roots)
    return dict(name=name,input=f,output=sorted([int(p),int(e)] for p,e in fact.items()),class_set=sorted(c),true_excess=S-2*n,minimum_deletion_deficiency=min(deltas),twelfth=roots)
def sum_certificate(name,f,n,E):
    func=run_path(str(root/'representation.py'))
    ds=func['representation'](sorted(f),E);assert len(set(ds))==len(ds) and all(0<d<n and n%d==0 for d in ds) and sum(ds)==E
    ids=sorted(func['ordinal'](d,sorted(f)) for d in ds)
    return dict(name=name,powers=sorted(f),differences=[ids[0]]+[b-a for a,b in zip(ids,ids[1:])])
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--generate',action='store_true');opts=p.parse_args()
 results=[check(name,f) for name,f in controls]
 if opts.generate:
    (root/'square-controls.json').write_text(json.dumps(results,indent=2)+'\n')
    ds=[sum_certificate(row['name'],row['input'],prod(p**a for p,a in row['input']),row['true_excess']) for row in results]
    (root/'seven-sums.json').write_text(json.dumps(ds)+'\n')
    print('distinct proper divisors giving each actual excess', [len(x['differences']) for x in ds])
