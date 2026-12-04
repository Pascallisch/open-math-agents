"""Classify every exponent successor modulo a common period using both exact identities."""
from pathlib import Path
import json,sys,runpy
primes=runpy.run_path(str(Path(__file__).with_name('deficiency_order_sieve.py')))['primes']

def classify(p,period,moduli):
    assert period%48==0
    exps=[n for n in range(0,period,16) if n%3!=2]
    used=[]
    for q in moduli:
        residue=p%q
        if not residue:
            continue
        if residue==1:
            if period%q:
                continue
            good=[pow((n+2)*pow(2,-1,q)%q,(q-1)//2,q)!=q-1 for n in range(q)]
            cycle=q
        else:
            if pow(residue,period,q)!=1:
                continue
            inv=pow(residue-1,-1,q)
            pinv=pow(residue,-1,q)
            nval=1
            squares={x*x%q for x in range(q)}
            good=[]
            while True:
                square=(nval-1)*inv*pow(2,-1,q)+p
                other=nval*pinv+2*(p-1)
                good.append(square%q in squares and (other%q!=0 or residue in squares))
                nval=nval*residue%q
                if nval==1:break
            cycle=len(good)
        new=[n for n in exps if good[n%cycle]]
        if len(new)<len(exps):
            used.append(q)
        exps=new
        if not exps:break
    return used,exps
def run(src,period,maxq,out):
    data=json.loads(Path(src).read_text())
    bases=data['remaining']
    qs=primes(maxq)[1:]
    covered={}
    remaining=[]
    for p in bases:
        used,exps=classify(p,period,qs)
        if not exps:
            covered[p]=used
        else:
            remaining.append(p)
    print('period',period,'moduli through',maxq,'input',len(bases),'covered',len(covered),'remaining',len(remaining),'first',remaining[:16],flush=True)
    Path(out).write_text(json.dumps({'period':period,'covered':covered,'remaining':remaining})+'\n')
if __name__=='__main__':
    run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
