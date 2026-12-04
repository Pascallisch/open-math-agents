"""Check all case receipts and rederive the native and prime-first prefix counts."""
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
import json,re,sys

def audit(folder, record, local=False):
    data=json.loads(record.read_text())
    src=folder.parent/'signed-excess'/'last.py'
    for path in (folder/'search.py',folder/'audit.cpp',folder/'remaining-plan.json',src):
        assert sha256(path.read_bytes()).hexdigest()==data['sources'][path.name]
    stamp=sha256(json.dumps(data['sources'],sort_keys=True).encode()).hexdigest()
    plan=json.loads((folder/'remaining-plan.json').read_text())
    assert {(r['fixed'],r['exponent']) for r in plan}=={(3,a) for a in range(10,65) if a%3!=2}|{(7,b) for b in range(6,37,3)}
    assert len(plan)==len(data['cases'])==48
    sieve=bytearray(b'\x01')*133109
    for p in range(2,isqrt(133108)+1):
        if sieve[p]: sieve[p*p::p]=bytes(len(sieve[p*p::p]))
    primes=[p for p in range(19,133109,3) if p>19 and sieve[p]]
    def upper(n,s,u,start):
        diff=u*s-2*(u-1)*n
        assert diff
        if diff<0: return u*s,(u-1)*n
        z=u**start
        if z*diff>=s: return 0,1
        while diff*z*u<s: z*=u
        return s*((u*z-1)//(u-1)),n*z
    mismatches=[]
    native_total=primary_total=0
    for row,case in zip(plan,data['cases']):
        t,e,u=row['fixed'],row['exponent'],10-row['fixed']
        assert case['scope']==row and case['fingerprint']==stamp
        n=169*361*t**e; s=183*381*((t**(e+1)-1)//(t-1))
        low=6 if u==7 else 66
        assert low==row['free_min']
        top,bot=upper(n,s,u,low)
        broad=[];narrow=[]
        max1=max2=0
        for r in primes:
            if top*(r+1)**3<=2*bot*r**3: break
            if 18%gcd(2*n*r*u,s*(r+1)):continue
            a,b=upper(n*r,s*(r+1),u,low)
            den=2*b-a
            cap1=(a+isqrt(2*a*b))//den; cap2=3*a//den
            if r<cap1: narrow.append(r);max1=max(max1,cap1)
            if r<cap2: broad.append(r);max2=max(max2,cap2)
            if cap1<=r<cap2: mismatches.append((t,e,r,cap1,cap2))
        assert row['largest']==max1 and row['prefixes']==len(narrow)
        py=case['checks']['python'];cpp=case['checks']['native']
        assert (py['fixed'],py['exponent'],py['rows'],py['largest_p'])==(t,e,len(narrow),max1)
        assert (cpp['fixed'],cpp['exponent'],cpp['rows'],cpp['prime_cap'],cpp['integral'])==(t,e,len(broad),max2,0)
        if local:
            stem=f'base{t}-exp{e}-{stamp[:10]}-'
            out=folder/'remaining'
            assert py==json.loads((out/(stem+'python.out')).read_text())
            nums=list(map(int,re.findall(r'\d+',(out/(stem+'native.out')).read_text())))
            assert nums==[cpp[k] for k in ('fixed','exponent','rows','prime_cap','exponent_contexts','prime_trials','integral')]
        native_total+=cpp['prime_trials'];primary_total+=py['counts']['penultimate_primes']
    print('verified 48/48 disjoint cases; no integral candidates')
    print('native trials',native_total,'prime-first penultimate-prime visits',primary_total)
    print('extra relaxed native rows (fixed base, exponent, first prime, exact cap, relaxed cap)',mismatches)

if __name__=='__main__':
    if '--collect' in sys.argv:
        folder=Path(sys.argv[1]); dest=Path(sys.argv[2])
        plan=json.loads((folder/'remaining-plan.json').read_text())
        sources={p.name:sha256(p.read_bytes()).hexdigest() for p in
            (folder/'search.py',folder/'audit.cpp',folder/'audit',folder/'remaining-plan.json',folder.parent/'signed-excess/last.py')}
        cases=[json.loads((folder/'remaining'/f"base{r['fixed']}-exp{r['exponent']}.json").read_text()) for r in plan]
        dest.write_text(json.dumps(dict(sources=sources,cases=cases),indent=1)+'\n')
        audit(folder,dest,True)
    else:
        here=Path(__file__).resolve().parent
        audit(here,here/'all-48-receipts.json')
