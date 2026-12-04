"""Generate implications for the 77-base menu at all positive pure 13 successor exponents."""
import argparse,json
from fractions import Fraction
from math import prod
from pathlib import Path


def main():
    a=argparse.ArgumentParser()
    a.add_argument('--plant',action='store_true')
    a.add_argument('--strict',action='store_true',help='Use the sharper envelope for exponent twelve.')
    a.add_argument('--excess',type=int,default=-24)
    a.add_argument('--abundancy-floor',type=Fraction,help='Use a specified positive rational lower floor.')
    opt=a.parse_args()
    raw=[json.loads(x) for x in Path(__file__).with_name('cancellation-E18-thirteen-six-blocks.jsonl').read_text().splitlines()]
    B=3**6*13*1471**4*8125931461**2
    S=1093*14*((1471**5-1)//1470)*(8125931461**2+8125931461+1)
    if opt.strict:
        Imax=Fraction(S,B)*prod(Fraction((p**13-1)//(p-1),p**12) for p,_ in raw)
    else:
        Imax=Fraction(S,B)*prod(Fraction(p,p-1) for p,_ in raw)
    scale=10**12
    floor=opt.abundancy_floor if opt.abundancy_floor is not None else 2-Fraction(24,B)
    if not 0<floor<=Imax:
        raise ValueError('abundancy floor must be positive and attainable in the envelope')
    gain=scale*(Imax/floor-1)
    budget=-(-gain.numerator//gain.denominator)
    def cost(p):return (scale*(2*p-1))//(2*p*p)
    raw.sort(key=lambda pf: (cost(pf[0])>budget, len(pf[1])**3/pf[0]),reverse=True)
    # Reverse the chosen branch order in the matrix to keep early fixed coordinates sparse.
    raw.reverse()
    ps=[p for p,_ in raw]
    chosen={p for p in ps if p not in (18379,19309,19927)}
    assert sum(cost(p) for p in set(ps)-chosen)<budget
    print(len(ps),budget)
    for p in ps:print(p,cost(p))
    def row(owner,l,z):
        if (l-1)%13:return
        power=(l-1)//13
        if z is None:
            z=next(pow(x,power,l) for x in range(2,l) if pow(x,power,l)!=1)
        roots={pow(z,i,l):i for i in range(13)}
        assert len(roots)==13 and pow(z,13,l)==1
        cols=[roots[pow(p,12*power,l)] for p in ps]
        rhs=sum(x for x,p in zip(cols,ps) if p in chosen)%13 if opt.plant else roots[pow(-opt.excess*pow(2*B,-1,l),power,l)]
        print(owner,*cols,rhs)
    row(-1,1093,None)
    for i,(p,fac) in enumerate(raw):
        assert prod(q**e for q,e in fac)==(p**13-1)//(p-1)
        for l,_ in fac:
            assert p%l!=1 and pow(p,13,l)==1
            row(i,l,p%l)


if __name__=='__main__':
    main()
