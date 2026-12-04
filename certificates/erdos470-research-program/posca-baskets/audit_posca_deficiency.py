"""Certify the global relative and absolute optima on Posca's three explicit finite baskets."""
import ast,json,re,subprocess,sys
from collections import defaultdict
from decimal import Decimal,localcontext
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path
root=Path(__file__).resolve().parent
S=1<<120
def weight(r):
    x=(r-1)/(r+1);w=x;t=F(0)
    for j in range(20):t+=2*w/(2*j+1);w*=x*x
    lo=int(t*S);hi=int((t+2*w/(41*(1-x*x)))*S)
    assert lo==hi
    return lo
def primes():
    out=[]
    for p in range(2731,3300,2):
        if all(p%q for q in range(3,int(p**.5)+1,2)):out.append(p)
    return out[:62]
def exact(P):
    m=prod(P);s=64*prod(p+1 for p in P);d=65*m-s
    return m,s,d
def main(binary):
    raw=(root/'min_deficiency.txt').read_text()
    selected=defaultdict(list)
    P=primes();assert len(P)==62 and P[-1]==3257
    weights={p:weight(F(p+1,p)) for p in P};target=weight(F(65,64))
    for line in raw.splitlines():
        if line.startswith('base='):b=int(line.split()[1]);continue
        extra=ast.literal_eval(line.split('extra=')[1]);fs=P[:b]+extra
        m,s,d=exact(fs);assert d>0
        with localcontext() as c:
            c.prec=80
            assert 'omega='+str(len(fs))+' ' in line
            assert 'log10(m)='+format(Decimal(m).log10(),'.2f')+' ' in line
            assert 'log10(d)='+format(Decimal(d).log10(),'.2f')+' ' in line
            assert 'rho=d/m='+format(d/m,'.3e')+' ' in line
            assert 'next-prime scale s/d='+str(s//d)+' ' in line
        selected[b].append(tuple(fs))
    queries=[]
    for b,rows in selected.items():
        # A competitor whose true log I is no smaller than the fifth's must reach its floor-weight sum minus 62.
        low=min(sum(weights[v] for v in fs) for fs in rows)-62
        queries.append(' '.join(map(str,[b,(62-b)//2,low,target,sum(weights[p] for p in P[:b]),*[weights[p] for p in P[b:]]])))
    raw2=subprocess.check_output([binary],input='\n'.join(queries)+'\n',text=True);full=defaultdict(list)
    for line in raw2.splitlines():
        b,x,y=map(int,line.split());h=(62-b)//2
        fs=tuple(P[:b]+[p for i,p in enumerate(P[b:b+h]) if x>>i&1]+[p for i,p in enumerate(P[b+h:]) if y>>i&1])
        m,s,d=exact(fs)
        if d>0:full[b].append((F(d,m),fs))
    result={}
    for b,orig in selected.items():
        ranked=sorted(full[b]);rel,win=ranked[0];positions=[next(i for i,x in enumerate(ranked,1) if x[1]==fs) for fs in orig]
        m0,s0,d0=exact(P[:b]);i=0
        while rel*m0*(P[b]**i)<=d0:i+=1
        small=[(exact(P[:b]+list(add))[2],add) for j in range(i) for add in combinations(P[b:],j)]
        absolute,added=min((d,x) for d,x in small if d>0)
        result[b]=dict(pool=62-b,reported_global_ranks=positions,exact_competitors=len(ranked),relative_min=str(rel),
                 abs_def_on_relative_winner=exact(win)[2],absolute_min=absolute,absolute_min_extras=list(added),
                 exact_small_subset_depth=i-1,exact_small_subsets=len(small),global_relative_winner_extras=list(win[b:]),
                 global_top_five=[list(row[1][b:]) for row in ranked[:5]])
        print(b,positions,len(ranked),'absolute is base',not added,'digits',len(str(absolute)),flush=True)
    (root/'audit-posca-deficiency.json').write_text(json.dumps(result))
if __name__=='__main__':main(sys.argv[1])
