"""Enumerate both surviving rank-eight 15Q supports, with unrestricted powers."""
from fractions import Fraction
from collections import Counter
from pathlib import Path
from sympy import primerange
import hashlib,json
from outer15_all_exponents import family,leastmax
ROOT=Path(__file__).resolve().parent

def run(small):
    stats=Counter();trace=hashlib.sha256();hits=[]
    def visit(P,I,left):
        if not left:
            result,counts,digest=family(15,24,30,P)
            stats['supports']+=1;stats['exponent_boxes']+=counts[0];stats['max_terminal']=max(stats['max_terminal'],P[-1])
            trace.update(f'{P} {counts} {digest}\n'.encode())
            if result:
                for U,n,sg in result:
                    out=dict(N=n,sigma=sg,E=30,prime_powers=[(3,1),(5,1)]+list(zip(P,U)),small_divisors=[j for j in range(1,31) if int(n)%j==0]);hits.append(out)
                    (ROOT/'ALERT-outer15-rank-eight.json').write_text(json.dumps(out)+'\n');raise RuntimeError(out)
            return
        assert I<2
        # Bernoulli gives (1-1/q)^left >= 1-left/q. Strict saturation implies q<2left/(2-I).
        cap=(2*left*I.denominator-1)//(2*I.denominator-I.numerator)
        for q in primerange(max(31,P[-1]+1),cap+1):
            q=int(q);J=Fraction(q,q-1)
            if I*J**left<=2:break
            visit(P+(q,),I*J,left-1)
    visit(tuple(small),leastmax(small),4)
    return dict(low=small,stats=stats,digest=trace.hexdigest(),hits=hits)

if __name__=='__main__':
    rows=[run(T) for T in [(13,19),(13,23)]]
    controls=[]
    for N,S,qs,U in [(15,24,(7,11,379),(1,1,1)),(9,13,(5,7),(2,2))]:
        e=30 if N==15 else 921
        out,_,_=family(N,S,e,qs);assert any(t==U for t,n,s in out);controls.append([N,S,e,qs,out])
    data=dict(rows=rows,controls=controls)
    (ROOT/'outer15-rank-eight.json').write_text(json.dumps(data,indent=2)+'\n');print(data)
