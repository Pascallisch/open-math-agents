"""Exact inverse of the reduced index for the two-singleton d=3 formal rows."""
import argparse
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from sympy import divisors, factorint, isprime


@lru_cache(maxsize=50000)
def factors(n):
    return tuple((int(p),int(e)) for p,e in factorint(n).items())


def scalar_rows(end):
    for a in range(7,end+1,4):
        if a%3==0:
            continue
        s=2*a-3
        f=4*a*a-9*a+3
        for d in divisors(f):
            if d*d>=f:
                break
            dd=f//d
            if (d+s)%3 or (dd+s)%3:
                continue
            p,q=(d+s)//3,(dd+s)//3
            if p<a+2 or gcd(a,p*q)>1 or not (isprime(p) and isprime(q)):
                continue
            assert a*(2*p+2*q+1)==3*p*q+3*p+3*q+2
            yield a,p,q


def inverse(a,p,q,stat):
    s=2*a-3
    cap=(2*a*p*q+a-2)//(a-1)  # largest integer strictly below I/(I-2)
    found=[]
    def visit(d,sd,used,known):
        stat['nodes']+=1
        num,den=s*d,a*sd
        if num<den:
            stat['overshoot']+=1
            return
        if num==den:
            found.append(d)
            return
        den//=gcd(num,den)
        assert den>1
        if any(den%w==0 for w in used):
            stat['sealed axis']+=1
            return
        w=max(w for w in known if den%w==0)
        if w in (p,q) or w==2 or w*w+w+1>cap:
            stat['base impossible']+=1
            return
        required=1
        tmp=den
        while tmp%w==0:
            tmp//=w
            required*=w
        power=w*w
        sigma=1+w+power
        next_used=used|{w}
        while sigma<=cap:
            if power>=required:
                next_known=known|{z for z,k in factors(sigma)}
                visit(d*power,sd*sigma,next_used,next_known)
            power*=w*w
            sigma=sigma*w*w+w+1
    visit(1,1,set(),{z for z,k in factors(a)})
    return found


def main():
    ap=argparse.ArgumentParser();ap.add_argument('limit',type=int);args=ap.parse_args()
    stat=Counter()
    rows=sorted(scalar_rows(args.limit))
    from hashlib import sha256
    print('row sha256',sha256(''.join(f'{a} {p} {q}\n' for a,p,q in rows).encode()).hexdigest())
    for a,p,q in rows:
        stat['formal']+=1
        if next((k for r,k in factors(a) if r==5),0)%2:
            stat['physical 5']+=1
            continue
        hits=inverse(a,p,q,stat)
        if hits:
            print('arithmetic cores',a,p,q,hits,flush=True)
            stat['cores']+=len(hits)
    print('through',args.limit,sorted(stat.items()))


if __name__=='__main__':
    main()
