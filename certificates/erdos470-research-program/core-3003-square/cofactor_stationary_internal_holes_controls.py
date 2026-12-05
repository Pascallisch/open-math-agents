"""Actual stationary products at shifted coefficients, recovered by both deletion joins."""
from argparse import ArgumentParser
from itertools import accumulate
import json
from math import gcd,prod
from pathlib import Path
from subprocess import run
from cofactor_stationary_edge_quotas import V,Y,X,K,primes
from cofactor_stationary_two_runs_controls import floor_log_ratio,digest
from cofactor_stationary_internal_holes_check import SCALE,search


def main():
    arg=ArgumentParser();arg.add_argument('binary',type=Path);options=arg.parse_args()
    ps=primes(V+1,Y)
    w=[2*SCALE//(2*p-1)+2*SCALE//(3*(2*p-1)**3) for p in ps];pre=list(accumulate(w,initial=0))
    records=[]
    for i,k,holes in [(0,410,[1,410]),(549830-604,601,[1,300,602]),(175533,517,[40,41,169])]:
        h=len(holes);n=k+h; row=(i,k,h,*holes)
        selected=[p for a,p in enumerate(ps[i:i+n]) if a not in holes]
        for shift in range(30):
            powers=[(p,2 if (p+shift)%7==2 else 4 if (p+shift)%5==1 else 6) for p in selected]
            B=prod(p**e for p,e in powers);sig=prod((p**(e+1)-1)//(p-1) for p,e in powers)
            if gcd(B,sig)==1:break
        else:raise AssertionError('coprime control unavailable')
        xp=pow(B,-1,sig)+sig;kp=(xp*B-1)//sig
        assert xp*B-kp*sig==1 and X*B-K*sig!=1
        t1=floor_log_ratio(xp,kp);t2=floor_log_ratio(xp,kp,SCALE)
        proc=run([str(options.binary.resolve()),str(h),str(k),str(k),str(t1)],capture_output=True,text=True,check=True)
        fwd=[tuple(map(int,s.split()[1:-1])) for s in proc.stdout.splitlines() if s.startswith('near ')]
        rev,_=search(h,ps,w,pre,target=t2,ranks=[k]); assert row in fwd and fwd==rev
        records.append(dict(row=row,power_classes=sorted(set(e for p,e in powers)),shift=shift,
                   B=digest(B),sigma=digest(sig),X=digest(xp),K=digest(kp),
                   original_discrepancy_sign=1 if X*B-K*sig>1 else -1,
                   forward_target=t1,reverse_target=t2,recovered_both=True,
                   full_envelope_returns=fwd))
    print(json.dumps(records,indent=2))


if __name__=='__main__':main()
