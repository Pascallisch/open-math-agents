"""Check every repeated terminal case by exact proper-divisor sums up to the excess."""
from pathlib import Path
from runpy import run_path
from math import gcd,isqrt
methods=run_path(str(Path(__file__).with_name('all_linear.py')))
primes_to,last,geo=(methods[k] for k in ('primes_to','last','geo'))
def run():
    first=last(lambda p:2304*p**3>2310*(p-1)**3)
    tested=0
    for p in primes_to(first):
        if p<=11:continue
        for a in range(1,6):
            A=1155*p**a;C=2304*geo(p,a)
            if 2*A<=C:continue
            for r in primes_to(last(lambda t:C*t*t>2*A*(t-1)**2)):
                if r<=p:continue
                for b in range(1,6):
                    h=A*r**b;s=C*geo(r,b)
                    if 2*h<=s:continue
                    q,rem=divmod(s,2*h-s)
                    q+=1
                    if not rem or q<=r or not methods['M']['prime'](q):continue
                    for c in range(2,6):
                        e=s*geo(q,c)-2*h*q**c
                        if e<=0 or s*geo(q,c-1)>=2*h*q**(c-1):continue
                        if 2304*geo(p,a-1)*geo(r,b)*geo(q,c)>=2*(h//p)*q**c:continue
                        if C*geo(r,b-1)*geo(q,c)>=2*(h//r)*q**c:continue
                        div=[1]
                        for v,j in [(3,1),(5,1),(7,1),(11,1),(p,a),(r,b),(q,c)]:
                            div=[d*v**k for d in div for k in range(j+1) if d*v**k<=e]
                        # The deficient preceding power gives e<s<2h<N.
                        assert e < s and e < h*q**c
                        ok=any(l<=e<=u for l,u in methods['new_intervals'](sorted(div)))
                        if not ok:raise ArithmeticError(('candidate',p,a,r,b,q,c,e))
                        tested+=1
    print('all repeated terminal cases semiperfect',tested)
if __name__=='__main__':run()
