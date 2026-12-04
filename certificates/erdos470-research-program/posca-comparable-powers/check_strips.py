"""Audit small terminal coefficients by lifting exact numerator residues."""
from fractions import Fraction
from math import gcd,isqrt
from pathlib import Path
from functools import lru_cache
import json

def main():
    rows=json.loads(Path(__file__).with_name('wheel.json').read_text())
    cases=[n for n in range(67,1001,2) if all(n%k for k in range(2,isqrt(n)+1)) and (n>150 or n in (67,73,107,137))]
    assert [r['q'] for r in rows]==cases
    for q,row in zip(cases,rows):
        period=row['period']
        # Verify return of both the power mod 1152 and full geometric sum mod 55.
        assert pow(q,period,1152)==1
        assert (pow(q,period,55*(q-1))-1)//(q-1)%55==0
        targets={67:210,73:360,107:62,137:8}
        target=targets.get(q,8)
        y,z=1,1
        for b in range(1,period+1):
            y=y*q%1152
            z=(q*z+1)%55
            h=17*pow(y,-1,48)%48
            for t in range(2,target,2):
                power=t*y-25*(q-1)
                if power%48 or (t*z-25*q)%55 or t%11==0:
                    continue
                sh=(power//48)%24
                if (h%8 in (3,7) and sh%4) or (h%8==7 and sh%8):
                    continue
                if (h%8!=1 or h%3==2) and sh%2:
                    continue
                if h%3==2 and sh%3:
                    continue
                raise AssertionError((q,b,t))
    # For q < 137 an absolute lower bound 8 alone does not give the advertised maximum.
    checked=max(Fraction(55*r['q'],r['smallest_t']*r['q']-25) for r in rows if 'smallest_t' in r)
    assert checked==Fraction(7535,1071)
    for q in cases:
        if q<137:
            assert q in (67,73,107)
    # Confirm the elementary sigma divisibility estimates directly on odd cofactors.
    for n in range(1,20001,2):
        if gcd(n,6)!=1:continue
        ds=[d for d in range(1,isqrt(n)+1) if n%d==0]
        S=sum(d+(n//d if d*d!=n else 0) for d in ds)
        assert n%3!=2 or S%3==0
        assert (n%8==1 and n%3==1) or S%2==0
        assert n%4!=3 or S%4==0
        assert n%8!=7 or S%8==0
    print('137 allowed primes, all exponent residues, global constant',checked)
    print('Smallest permitted coefficients bounded below by 210, 360, 62, 8 on the four small bases.')
    print('Checked elementary divisor-sum congruences on odd cofactors coprime to six through 20000.')

if __name__=='__main__':
    main()
