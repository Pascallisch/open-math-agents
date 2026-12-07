from seed import *
from p15lib import *
import json,sys
rows=[]
def run(label,G,SG):
    o=sum_size_test(104*SG,105*G)
    rec=dict(seed=label,digitsG=len(str(G)),gcd_G_sG=int(gcd(G,SG)),gcd_sG_105x157=int(gcd(SG,105*157)),status=o['status'])
    for k in ('rmin','rmax','smax','S','rho','ncand','sols'):
        if k in o: rec[k]=str(o[k]) if k not in('ncand','sols') else o[k]
    if 'rho' in o: rec['rho_over_S']=float(o['rho'])/float(o['S'])
    rows.append(rec); print(json.dumps(rec)); sys.stdout.flush()
# Control: Terra's certified prefix H0*t^2 reproduces her numbers
t=mpz(1000000000000000079); run("trap*t^2 (Terra control)",H0*t*t,S0*geo(t,2))
# Fresh physical seed 1: rank-14 seed itself, two terminals
run("rank14 H14",H14,S14)
# Fresh physical seeds: H14*t^a, H0*t^a for certified fresh primes t
for t in (10**19+51, 10**20+39, 10**24+7, 10**30+57):
    assert gmpy2.is_prime(t,60)
    for a in (1,2,3):
        run(f"rank14*({t})^{a}",H14*mpz(t)**a,S14*geo(t,a))
        run(f"trap*({t})^{a}",H0*mpz(t)**a,S0*geo(t,a))
json.dump(rows,open('fixed.json','w'),indent=1)
