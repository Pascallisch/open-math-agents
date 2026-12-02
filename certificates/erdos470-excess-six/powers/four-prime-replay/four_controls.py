"""Check both terminal solvers on constructed positive examples at every strategy limit."""
from collections import Counter
from math import gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from four import roots
from four_verify import tail

def run():
    cases=0;calls=0;alternatives=0;kinds=Counter()
    for r in range(13,110,6):
        for s in range(r+6,183,6):
            P=r*s;S=(r+1)*(s+1)
            if gcd(P,S)!=1:continue
            least=pow(S,-1,P)
            b=least+P*((4-least)*pow(P,-1,6)%6)
            for bump in (0,6):
                z=b+bump*P
                c=(z*S-1)//P
                assert c%6==3 and z%6==4 and c*P+1==z*S
                d=c-z;q=7;C=c*z-d
                bottom=max(q+1,z//d+1)
                top=(z+isqrt(C-1))//d
                expected=set()
                for x in range(bottom,top+1):
                    y,rem=divmod(z*(x+1)-1,d*x-z)
                    if not rem and x%6==y%6==1 and y>x:expected.add((x,y))
                assert (r,s) in expected
                cases+=1;alternatives+=len(expected)-1
                for bound in (0,1,2,5,32,2400):
                    for solver in (roots,tail):
                        observed=list(solver(c,z,q,kinds,bound))
                        assert len(observed)==len(set(observed)) and set(observed)==expected
                        calls+=1
    print('positive equations',cases,'solver replays',calls,'alternative true ordered solutions',alternatives,'work',dict(kinds))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
