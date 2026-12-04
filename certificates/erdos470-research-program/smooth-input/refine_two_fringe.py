"""Check high possible fringe values by exact small-divisor patterns and index bounds."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import prod, gcd, isqrt
from pathlib import Path
import json,runpy,sys

module=runpy.run_path(str(Path(__file__).with_name('two_exterior_fringe.py')))
P=module['P']
boxes=module['threshold']['out']
necessary_core=module['necessary_core']

@lru_cache(None)
def represented(n,E):
    bits=1; mask=(1<<(E+1))-1
    for d in range(1,E+1):
        if n%d==0:
            bits=(bits|(bits<<d))&mask
            if bits>>E:return True
    return False

def index(p,e):
    return F(p,p-1) if e is None else F(p**(e+1)-1,(p-1)*p**e)

def prime(k):
    return k>1 and all(k%j for j in range(2,isqrt(k)+1))

def exterior_options(E):
    # List the cases with 0, 1 or 2 known primes <= E. Larger primes
    # contribute no small divisor. Their maximal index uses the next primes.
    small=[p for p in range(37,E+1) if prime(p)]
    big=[p for p in range(max(37,E+1),max(37,E+1)+80) if prime(p)][:2]
    assert len(big)==2
    for count in range(3):
        for pair in combinations(small,count):
            yield pair,prod(index(p,None) for p in (*pair,*big[:2-count]))

def viable(e,free,E):
    base=necessary_core(e,free,E)
    if base is None or represented(base,E):return False
    upper=prod(index(p,None if j in free else e[j]) for j,p in enumerate(P))
    axes=[(p,e[j]) for j,p in enumerate(P) if j in free and p**(e[j]+1)<=E]
    odd=bool(E%2)
    def explore(n,U,i):
        if U<=2 or represented(n,E):return False
        if i==len(axes):return True
        p,a=axes[i];tail=index(p,None)
        while p**(a+1)<=E:
            s=(p**(a+1)-1)//(p-1)
            if not (odd and a%2) and E%gcd(s,n)==0 and explore(n,U*index(p,a)/tail,i+1):return True
            a+=1
            if n%p**a:n*=p
        return explore(n,U,i+1)
    for pair,extra in exterior_options(E):
        if explore(base*prod(pair),upper*extra,0):return True
    return False

if __name__=='__main__':
    minimum=int(sys.argv[1]);cases=[]; table={}
    for _,C,_,(_,e,free) in boxes:
        for E in range(minimum,C):
            if viable(e,free,E):
                cases.append((E,e,free));table[E]=table.get(E,0)+1
    print('surviving excesses',sorted(table.items()))
    if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(cases)+'\n')
