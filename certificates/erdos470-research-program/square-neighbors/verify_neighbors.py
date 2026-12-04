"""Independent standard-library check of both square neighbors."""
from hashlib import sha256
from math import gcd, isqrt
import argparse, json
from pathlib import Path


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('receipt',type=Path)
    args=parser.parse_args()
    reference=json.loads(args.receipt.read_text())
    limit=reference['limit']
    assert 3<=limit<=300000
    # If x+eps=b*r then r+1 divides 2(b+eps)^2. Enumerate r+1 as
    # 2*d*f, with d|b+eps, f|d, gcd(f,(b+eps)/d)=1.
    divs=[[] for _ in range(limit+2)]
    sigma=[0]*(limit+2)
    omega=[0]*(limit+2)
    for d in range(1,limit+2):
        prime=d>1 and not omega[d]
        for v in range(d,limit+2,d):
            divs[v].append(d)
            sigma[v]+=d
            if prime:omega[v]+=1
    def prime(n):
        if n<=limit+1:return n>1 and len(divs[n])==2
        return all(n%p for p in range(3,isqrt(n)+1,2)) if n%2 else False
    def divisor_sum(n):
        # Independent exact factorization of the other odd neighbor.
        t=n;total=1;p=3
        while p*p<=t:
            if t%p==0:
                power=p
                while t%p==0:
                    t//=p
                    power*=p
                total*=(power-1)//(p-1)
            p+=2
        return total*(t+1) if t>1 else total
    def square_root_divisor(n):
        out=1
        p=2
        while p*p<=n:
            e=0
            while n%p==0:n//=p;e+=1
            out*=p**((e+1)//2)
            p=3 if p==2 else p+2
        return out*n
    cores=shifts=survivors=largest=0
    hits=[];digest=sha256()
    for b in range(3,limit+1,2):
        if omega[b]<2:continue
        cores+=1
        sb=sigma[b]
        # Any completion already requires sigma(b)|2*x², hence x is a
        # multiple of this root. Account for t too with a gcd below.
        root=square_root_divisor(sb//gcd(sb,2))
        for eps in (-1,1):
            a=b+eps
            valid=[]
            for d in divs[a]:
                for f in divs[d]:
                    if gcd(f,a//d)!=1:continue
                    r=2*d*f-1
                    if r<3:continue
                    shifts+=1
                    if b%r==0:continue
                    x=b*r-eps
                    if x%root:continue
                    denominator=sb*d*f
                    h=gcd(x,denominator)
                    if x%(denominator//h) or not prime(r):continue
                    target=(x//h)*(x//(denominator//h))
                    other=divisor_sum(x-eps)
                    valid.append((r,x,target,other))
                    if target==other:hits.append({'b':b,'eps':eps,'r':r,'x':x,'n':x*x-1})
            for r,x,target,other in sorted(valid):
                digest.update(f'{b} {eps} {r} {x} {target} {other}\n'.encode())
                survivors+=1;largest=max(largest,x*x-1)
    assert reference['counts']==dict(cores=cores,even_divisors=shifts,neighbor_divides=survivors)
    assert reference['sha256_rows']==digest.hexdigest() and reference['hits']==hits
    assert reference['largest_tested_n_after_divisibility']==largest
    print('Independent counts',cores,shifts,survivors,'full hits',len(hits))
    print('Full-row SHA256',digest.hexdigest(),'largest surviving N',largest)


if __name__=='__main__':main()
