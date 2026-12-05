"""Expand the supplied divisor omissions without rerunning their construction."""
from math import prod,gcd,isqrt
from pathlib import Path
p=Path(__file__).with_name('rough-primitive-square-omissions.tsv')
primes=[n for n in range(5,354) if n%3==2 and all(n%d for d in range(2,isqrt(n)+1)) and n!=251]+[383]
N=prod(primes)**2
S=prod(q*q+q+1 for q in primes)
H=prod(primes[:3])**2
chain=[1]
for q in primes[3:]:
    for _ in range(2):
        chain.append(chain[-1]*q)
coins=[]
for line in p.read_text().splitlines()[1:]:
    row,*digits=map(int,line.split())
    assert all(0<d<H and H%d==0 for d in digits)
    coins.extend(d*chain[row] for d in digits)
assert len(coins)==len(set(coins))==277 and sum(coins)==S-2*N>0
assert all(N%d==0 and 0<d<N for d in coins)
assert gcd(N,S)==1 and all((q+1)*(S//(q*q+q+1))<2*(N//q) for q in primes)
print('Verified 277 distinct omissions, gcd one and all 36 primitive-abundance inequalities on',len(str(N)),'digits.')
