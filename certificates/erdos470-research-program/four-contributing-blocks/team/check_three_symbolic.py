"""Check every index projection required by the two unrestricted third-base ranges."""
import json
from itertools import product
from fractions import Fraction
from functools import lru_cache
from math import prod
from pathlib import Path
from audit_duet_0704 import intervals

def main():
    home=Path(__file__).parent
    original=json.loads((home.parents[1]/'fifty-divisors'/'mersenne-all-excess.json').read_text())
    certs=[dict(c['factors']) for c in original['certificates']]
    ms=(3,7,31,127,8191,131071,524287,2147483647)
    def ratio(q,e):
        return Fraction(q,q-1) if e is None else Fraction(q**(e+1)-1,(q-1)*q**e)
    base=3*5*7*31
    s,I=intervals(base)
    assert I==[(0,1),(3,13),(15,16),(18,s-18),(s-16,s-15),(s-13,s-3),(s-1,s)]
    assert s==2889 and 1024+5*373==2889
    for q,Rmax in ((59,667867),(109,10078039)):
        assert max(a.get(5,0) for a in certs)<=6 and max(a.get(q,0) for a in certs)<=2
        hit=0;sig=set();smallest_s=None
        for u,v in product((1,2,3,4,5,6,None),(1,2,None)):
            for mask in product((0,1),repeat=8):
                f={5:u,q:v,**dict(zip(ms,mask))}
                if any(all(t in f and (f[t] is None or f[t]>=e) for t,e in c.items()) for c in certs):continue
                cap=prod(ratio(t,e) for t,e in f.items())*Fraction(2**60,2**60-2)
                if cap*Fraction(10001,10000)<=2:continue
                hit+=1;sig.add((u,v));assert mask[0]==mask[1]==mask[2]==1
                assert u in (2,5) if q==59 else u==5 or (u in (6,None) and v==1)
                # None has lower exponent 7 or 3 in its respective coordinate.
                uu=u or 7;vv=v or 3
                core={3:1,5:uu,7:1,31:1,q:vv}
                num=prod(t**e for t,e in core.items());S=prod(sum(t**i for i in range(e+1)) for t,e in core.items())
                subtotal=S-num
                smallest_s=subtotal if smallest_s is None else min(smallest_s,subtotal)
                assert 2*Rmax<=subtotal-35
        print(q,'Euler cells surviving beyond 10000',hit,'exponent cap cells',sorted(map(str,sig)),
              'smallest proper-subtotal',smallest_s,'ordinary terminal cap',Rmax)
    print('genuine starter intervals',I,'sum',s)

if __name__=='__main__':main()
