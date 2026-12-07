"""AE-P15 scan: G=H*t^a, two fresh terminals of any gap. Exact sum-congruence + size test per (t,a).
Part B: first N primes above the deficiency floor B//d0 (near-boundary countercontrol zone).
Part L: log-grid random primes per decade up to the tail bound."""
import sys, json, random, time
from seed import *
from p15lib import *
import gmpy2
from gmpy2 import mpz, gcd
random.seed(20261207)
NB=int(sys.argv[1]) if len(sys.argv)>1 else 2000
PER=int(sys.argv[2]) if len(sys.argv)>2 else 20
out=open('scan.jsonl','w'); summ={}
def one(base,H,S,t,a,part):
    t=mpz(t); G=H*t**a; V=geo(t,a); SG=S*V
    phys = (H%t!=0) and gcd(SG,105*157)==1 and gcd(G,SG)==1
    o=sum_size_test(104*SG,105*G,maxcand=10**5)
    key=(base,a,part,o['status'],bool(phys)); summ[key]=summ.get(key,0)+1
    rec=None
    if o['status'] in('sum_window_tested','unresolved') or o.get('sols'):
        rec=dict(base=base,a=a,part=part,t=int(t),phys=bool(phys),status=o['status'],ncand=o.get('ncand'),sols=o.get('sols'),
                 S=str(o.get('S')),rho=str(o.get('rho')),d=str(o.get('d')))
        out.write(json.dumps(rec)+"\n"); out.flush()
    return o
t0=time.time()
for base,H,S,tail in (("rank14",H14,S14,200),("trap",H0,S0,98)):
    A=104*S;B=105*H;d0=B-A
    floor=B//d0
    for a in range(1,7):
        t=floor-1
        for i in range(NB):
            t=gmpy2.next_prime(t); one(base,H,S,t,a,'B')
        for e in range(len(str(floor))-1,tail):
            for j in range(PER):
                lo=max(10**e,int(floor)+1); hi=10**(e+1)
                t=gmpy2.next_prime(random.randrange(lo,hi)); one(base,H,S,t,a,'L')
    print(base,'done',round(time.time()-t0,1),'s',flush=True)
json.dump({"|".join(map(str,k)):v for k,v in sorted(summ.items())},open('scan_summary.json','w'),indent=1)
for k,v in sorted(summ.items()): print(k,v)
