"""Search all seed exponents with a prescribed number of squared fresh primes."""
from bisect import bisect_left,bisect_right
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt,prod
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import squared_witness as base
from audit_square22 import segments,admissible
from audit22 import solve

def info(row,P,S):
    n=P;s=S;u=S;d=P
    for p,e,f in row:
        t=p**e;ss=(p*t-1)//(p-1)
        n*=t;s*=ss
        if f:u*=p;d*=p-1
        else:u*=ss;d*=t
    return n,s,u,d

def axes_for_prefix(row,P,S):
    """Partition whenever the seed limit crosses 2 on a proper prefix."""
    n,s,u,d=info(row,P,S)
    assert s<2*n and u>2*d
    corner=row[:]
    def advance(p,e):
        while True:
            e+=4 if p==3 else 2
            if admissible(p,e):return e
    while True:
        corner=[(p,advance(p,e) if f else e,f) for p,e,f in corner]
        m,v,_,_=info(corner,P,S)
        if v>=2*m:break
    start=row[:]
    for i,(p,bound,free) in enumerate(corner):
        if not free:continue
        e=start[i][1]
        while e<bound:
            cell=start[:];cell[i]=(p,e,False)
            yield cell
            e=advance(p,e)
        start[i]=(p,bound,True)

def cap(u,d,k):
    lo=1;hi=(2*d*k-1)//(2*d-u)+1
    while hi-lo>1:
        n=(lo+hi)//2
        if u*(n*n+n+1)**k>2*d*n**(2*k):lo=n
        else:hi=n
    return lo

def main():
    K=int(sys.argv[1]);stats=Counter();hard=[]
    def visit(row,P,S,tail,k):
        n,s,u,d=info(row,P,S)
        if s>=2*n:return
        if u>=2*d:
            assert u>2*d
            for c in axes_for_prefix(row,P,S):visit(c,P,S,tail,k)
            return
        hi=cap(u,d,k)
        lo=max(23,tail[-1]+1 if tail else 23)
        if k==1:
            lo=max(lo,2*n//(2*n-s))
            if lo>hi:return
            stats['last_rows']+=1
            stats['max_terminal']=max(stats['max_terminal'],hi)
            stats['sum_terminal_width']+=hi-lo+1
            if hi>base.LIMIT:hard.append([row,P,S,tail,k,lo,hi])
            for q in base.eligible[bisect_left(base.eligible,lo):bisect_right(base.eligible,min(hi,base.LIMIT))]:
                v=q*q+q+1
                if gcd(P,v)>1 or S%q==0:continue
                stats['final_supports']+=1
                cnt,roots=solve(P*q*q,S*v,22)
                stats['seed_quotients']+=cnt
                if roots:
                    X,Y=roots[0]
                    M=(X//3)*(Y//5)*P*q*q
                    V=((X-1)//2)*((Y-1)//4)*S*v
                    rec=dict(N=M,sigma=V,seed_powers=[X,Y],tail=tail+[q])
                    Path(__file__).with_name('ALERT-SQUARE-AXES.json').write_text(json.dumps(rec))
                    raise RuntimeError(rec)
            return
        if hi>base.LIMIT:hard.append([row,P,S,tail,k,lo,hi])
        for p in base.eligible[bisect_left(base.eligible,lo):bisect_right(base.eligible,min(hi,base.LIMIT))]:
            v=p*p+p+1
            if gcd(P,v)>1 or S%p==0:continue
            stats['prefixes']+=1
            visit(row,P*p*p,S*v,tail+[p],k-1)
    for a,free in [(1,False),(13,True)]:visit([(3,a,free),(5,6,True)],1,1,[],K)
    out=Path(__file__).with_name(f'squared-profile-{K}.json')
    out.write_text(json.dumps(dict(k=K,counts=stats,hard=hard)))
    print(out.name,stats,'hard',len(hard),flush=True)

if __name__=='__main__':main()
