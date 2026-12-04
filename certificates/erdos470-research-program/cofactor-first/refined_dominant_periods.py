"""Close wide-search leftovers with prime-specific order certificates."""
from pathlib import Path
import json,sys
import sympy as sp
from dominant_whole_exponents import norm_mask
root=Path(__file__).resolve().parent

def obstruction(q,e,M,t):
    a=q%t
    if a==1:
        if M%t:return False
        s=(e+1)%t
    elif a==0:s=1
    else:
        if pow(a,M,t)!=1:return False
        s=(pow(a,e+1,t)-1)*pow(a-1,-1,t)%t
    return pow(2*(s-2*a)%t,(t-1)//2,t)==t-1

def main(cap,pcap,cpp=0):
    if cpp:
        file=(root/f'audit-dominant-{cap}-5040.txt').read_text().splitlines()
        assert file[-1].startswith('counts ')
        moduli=sorted([16]+list(map(int,(d+1 for d in sp.divisors(5040) if d>1 and sp.isprime(d+1)))))
        z=dict(moduli=moduli,survivors=[])
        for line in file[:-1]:
            q=int(line);m,_=norm_mask(q,5040,2,moduli);z['survivors'].append((q,m.bit_count(),0))
    else:z=json.loads((root/f'dominant-whole-exponents-{cap}-5040.json').read_text())
    out=[];live=[]
    primes=list(map(int,sp.primerange(3,pcap+1)))
    for q,num,first in z['survivors']:
        m,_=norm_mask(q,5040,2,z['moduli']);assert m.bit_count()==num
        active=[n for n in range(1,5040,2) if m>>n&1];M=5040;records=[]
        for factor in (1,2,3,5,11,13):
            cells=[r+j*M for r in active for j in range(factor)];M*=factor;active=[]
            for r in cells:
                t=next((t for t in primes if obstruction(q,r,M,t)),None)
                if t is None:active.append(r)
                else:records.append(dict(residue=r,period=M,prime=t))
            if not active:break
        out.append(dict(q=q,exclusions=records))
        if active:live.append(dict(q=q,residues=active,period=M))
    (root/(f'refined-dominant-{cap}-{pcap}'+('-cpp.json' if cpp else '.json'))).write_text(json.dumps(dict(cap=cap,used_primes_to=pcap,records=out,remaining=live)))
    print(len(out),'residual',live,'largest test',max(r['prime'] for z in out for r in z['exclusions']),flush=True)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
