"""Periodic terminal-coefficient restrictions in 48 sigma(U)=55U+25."""
from fractions import Fraction as F
from math import gcd,isqrt
import json
from pathlib import Path

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def sigma_divisor(v):
    # v fixes the cofactor modulo 48, and all cofactors are coprime to six.
    evens={1:0,3:2,5:1,7:3}[v%8]
    if v%3==2:
        return 3*2**max(evens,1)
    return 2**evens

def wheel(q):
    # The largest 48*d is 1152. It contains all smaller moduli.
    y,T=1,1
    residues={}
    values=[]
    while True:
        y=y*q%1152
        T=(q*T+1)%55
        v=17*pow(y,-1,48)%48
        modulus=48*sigma_divisor(v)
        s0=25*(q-1)*pow(y,-1,modulus)%modulus or modulus
        key=(s0,modulus,T)
        if key not in residues:
            residues[key]=next((k for k in range(s0,s0+55*modulus,modulus)
                                if (T*k-25*q)%55==0 and k%11),None)
        values.append(residues[key])
        if (y,T)==(1,1):
            break
    ok=[t for t in values if t is not None]
    if not ok:
        return {'q':q,'period':len(values),'possible_residues':0}
    t=min(ok)
    return {'q':q,'period':len(values),'possible_residues':len(ok),'smallest_t':t,
            'quadratic_factor':str(F(55*q,t*q-25))}

def main():
    allowed=[p for p in range(67,1001) if prime(p) and (p>150 or p in (67,73,107,137))]
    rows=[wheel(q) for q in allowed]
    for bound in (400,1000):
        candidates=[r for r in rows if r['q']<=bound and r.get('smallest_t')]
        print('through',bound,'worst',max(candidates,key=lambda r:F(r['quadratic_factor'])))
    print('first four',rows[:4])
    print('total bases',len(rows),'complete exponent periods tested',sum(r['period'] for r in rows))
    return rows

if __name__=='__main__':
    rows=main()
    import sys
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(rows,indent=2)+'\n')
