"""Exact elimination of the mandatory-row survivors and optional-row density."""
from fractions import Fraction as F
from math import prod
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fourth_character import coordinate
from smooth_target import prep

def forbidden(row):
    v=row['v'];lam=row['lam'];Q=(2,3,7,19,lam)
    P,H,U,_=prep(Q)
    dropped=[p for p in P if p%5==1 and (coordinate(lam,p)-sum(t*coordinate(q,p) for t,q in zip(v,Q[:4])))%5]
    assert not set(dropped).intersection(H)
    bound=U*prod(F(p,p+1) for p in dropped)
    assert bound<2
    return dict(lam=lam,exponent_vector=v,forbidden_bases=dropped,index_upper_ceiling=(10**9*bound.numerator+bound.denominator-1)//bound.denominator)

def density(k):
    Q=(2,3,7,19);P,H,U,_=prep(Q);X=1000001
    T=F(2*X,2*X-1)*prod(F(q,q-1) for q in Q[1:])/(X-1)
    U/=1-T
    rows=[p for p in P if p%5==1 and p not in H][:k]
    suffix_num=[1]*(k+1);suffix_den=[1]*(k+1)
    for i in range(k-1,-1,-1):
        suffix_num[i]=suffix_num[i+1]*rows[i]
        suffix_den[i]=suffix_den[i+1]*(rows[i]+1)
    def visit(i,a,b):
        if a<=2*b:return 0
        if a*suffix_num[i]>2*b*suffix_den[i]:return 5**(k-i)
        p=rows[i]
        return visit(i+1,a,b)+4*visit(i+1,a*p,b*(p+1))
    good=visit(0,U.numerator,U.denominator)
    relative=F(4,5**9)*F(good,5**k)
    return dict(rows=rows,accepted_optional_weight=good,total_optional_weight=5**k,
                final_fraction=[relative.numerator,relative.denominator],decimal=float(relative))
if __name__=='__main__':
    root=Path(__file__).resolve().parent
    rr=json.loads((root/'fourth-prime-scan-1000-50000000.json').read_text())['actual_survivors']
    final=dict(eliminations=[forbidden(z) for z in rr],density=density(int(sys.argv[1])))
    out=root/f'optional-fourth-{sys.argv[1]}.json';out.write_text(json.dumps(final))
    print(out.name,'eleven bounds',max(x['index_upper_ceiling'] for x in final['eliminations']),'density',final['density'],flush=True)
