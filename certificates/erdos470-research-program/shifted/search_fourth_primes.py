"""Exhaust fourth-shift primes over an interval against the conductor-25 and probe constraints."""
from math import isqrt
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fourth_character import coordinate,group,bound
from smooth_target import prep,F

def run(lo,hi):
    stats={};hits=[]
    thresholds=(1000,2500,10000,100000)
    groups={}
    for start in thresholds:
        ps=bound(7,start)['rows']
        tables=[[coordinate(x,p) if x%p else -1 for x in range(p)] for p in ps]
        M=group(7,ps[:4]);fast=[None]*625
        for c,v in M.items():
            idx=sum(h*(5**i) for i,h in enumerate(c))
            fast[idx]=([sum(e*coordinate(q,p) for e,q in zip(v,(2,3,7,19)))%5 for p in ps[4:]],sum(e*coordinate(q,25) for e,q in zip(v,(2,3,7,19)))%5,v)
        groups[start]=(ps,tables,fast)
    c25=[coordinate(x,25) if x%5 else -1 for x in range(25)]
    flags=bytearray([1])*(hi+1);flags[:2]=bytes(2)
    for p in range(2,isqrt(hi)+1):
        if flags[p]:flags[p*p::p]=bytes(len(flags[p*p::p]))
    for j,x in enumerate(thresholds):
        start=max(lo,x);stop=min(hi,thresholds[j+1]-1 if j+1<len(thresholds) else hi)
        if stop<start:continue
        ps,tabs,fast=groups[x];A,B,C,D=tabs[:4]
        count=0;pass_count=0
        for lam in range(start+(start%2==0),stop+1,2):
            if not flags[lam]:continue
            count+=1
            idx=A[lam%11]+5*B[lam%31]+25*C[lam%41]+125*D[lam%71]
            ex,mod25,v=fast[idx]
            if c25[lam%25]==mod25:continue
            if any(tab[lam%p]!=z for p,tab,z in zip(ps[4:],tabs[4:],ex)):continue
            pass_count+=1
            # Check all fifth rows that the true four-shift reciprocal estimate
            # forces for this actual prime, which can be stronger than the uniform bins.
            _,forced,U,_=prep((2,3,7,19,lam))
            actual=[p for p in forced if p%5==1]
            if all(coordinate(lam,p)==sum(e*coordinate(q,p) for e,q in zip(v,(2,3,7,19)))%5 for p in actual):
                hits.append(dict(lam=lam,v=v,actual_rows=actual))
        stats[x]=dict(interval=[start,stop],tested=count,uniform_pass_count=pass_count)
    return dict(scope=[lo,hi],counts=stats,actual_survivors=hits)
if __name__=='__main__':
    lo,hi=map(int,sys.argv[1:])
    z=run(lo,hi)
    out=Path(__file__).with_name(f'fourth-prime-scan-{lo}-{hi}.json')
    out.write_text(json.dumps(z));print(out.name,z['counts'],[a['lam'] for a in z['actual_survivors']],flush=True)
