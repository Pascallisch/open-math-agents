"""Candidate signed companions with independent odd prime group orders on A-18."""
import argparse
import json

from sympy import isprime, sieve


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--upper",type=int,default=100000000)
    args=parser.parse_args()
    t=21339984**2-5
    found=[]
    for r in sieve.primerange(10000002,(args.upper-1)//2+1):
        # p=2r+1 must be 4 modulo 5 and 3 modulo 8 in this menu.
        if r%20!=9:
            continue
        p=2*r+1
        if not isprime(p) or pow(t,(p-1)//2,p)!=1:
            continue
        q=p*p+p+1
        s=(q+1)//2
        if not isprime(q) or not isprime(s):
            continue
        if pow(22,(q-1)//2,q)!=1 or pow(t,(q-1)//2,q)!=q-1:
            continue
        found.append([p,r,q,s])
    print(json.dumps(dict(upper=args.upper,rows=found),separators=(",",":")))


if __name__=="__main__":
    main()
