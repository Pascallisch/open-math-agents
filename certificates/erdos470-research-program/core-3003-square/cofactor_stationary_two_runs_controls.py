"""Plant two actual positive prime-power products at shifted stationary coefficients."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, prod
from pathlib import Path
from subprocess import run
from cofactor_stationary_two_runs_check import cubic_witness
from cofactor_stationary_edge_quotas import V,Y,K,X,primes


SCALE=1<<85


def floor_log_ratio(x,k,scale=SCALE):
    # Clip the small argument to a 70-place rational bracket before taking six and seven terms.
    n=10**70
    t=(x-k)*n//k
    assert 0<t+1<n
    low,high=Fraction(t,n),Fraction(t+1,n)
    terms=lambda z,m:sum(((-1)**(j-1)*z**j/j for j in range(1,m+1)),Fraction())
    lower=int(scale*terms(low,6)); upper=int(scale*terms(high,7))
    assert lower==upper
    return lower


def digest(x):
    return sha256(x.to_bytes((x.bit_length()+7)//8,'big')).hexdigest()


def original_and_controls(binary):
    pool=primes(V+1,Y)
    original=floor_log_ratio(X,K)
    assert original==(95<<64)+4280073813880416755
    out=[]
    for i,a,j,b,tag in [(0,3,5,407,0), (21039,211,len(pool)-390,390,1),
                        (11111,64,177777,431,2)]:
        chosen=pool[i:i+a]+pool[j:j+b]
        squares=[p for p in chosen if not cubic_witness(p)][:3*tag]
        for shift in range(32):
            powers=[(p,2 if p in squares else (6 if (p+shift)%5==1 else 4)) for p in chosen]
            B=prod(p**e for p,e in powers)
            sigma=prod((p**(e+1)-1)//(p-1) for p,e in powers)
            if gcd(B,sigma)==1:
                break
        else:
            raise AssertionError('coprime shifted control unavailable')
        x=pow(B,-1,sigma)+sigma
        k=(x*B-1)//sigma
        original_discrepancy=X*B-K*sigma-1
        assert x*B-k*sigma==1 and original_discrepancy!=0
        target=floor_log_ratio(x,k)
        proc=run([str(binary),str(a+b),str(a+b),str(a),str(a),'2',str(target)],
                check=True,capture_output=True,text=True)
        hits=[list(map(int,row.split()[1:5])) for row in proc.stdout.splitlines() if row.startswith('hit ')]
        assert hits==[[i,a,j,b]]
        out.append(dict(indices=[i,a,j,b],squared=squares,shift=shift,
                   original_discrepancy_sign=1 if original_discrepancy>0 else -1,
                   digest_B=digest(B),digest_sigma=digest(sigma),digest_X=digest(x),digest_K=digest(k),
                   target=target,observed=hits,summary=proc.stdout.splitlines()[-1]))
    return dict(original_target=original,positive=out)


if __name__=='__main__':
    arg=ArgumentParser();arg.add_argument('binary',type=Path)
    print(json.dumps(original_and_controls(arg.parse_args().binary.resolve()),indent=2))
