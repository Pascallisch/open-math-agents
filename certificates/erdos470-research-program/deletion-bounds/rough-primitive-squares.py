"""A coprime 36-prime primitive abundant square, with explicit distinct omissions."""

from hashlib import sha256
from itertools import accumulate
from math import gcd, isqrt, prod
from pathlib import Path


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def old_control():
    factors = {3:4,5:2,13:2}
    n = prod(p**e for p,e in factors.items())
    sigma = prod((p**(e+1)-1)//(p-1) for p,e in factors.items())
    omitted = sorted(3*d for d in (169,135,117,75,45,39,27,25,15,9,5))
    assert sum(omitted)==sigma-2*n==1983 and len(omitted)==len(set(omitted))
    assert all(0<d<n and n%d==0 for d in omitted)
    for p,e in factors.items():
        old_block=(p**(e+1)-1)//(p-1)
        assert (sigma//old_block)*((p**e-1)//(p-1))<2*(n//p)
    print("Team Existence earlier true primitive square",n,"gcd",gcd(n,sigma),
          "excess",sum(omitted),"omitted",omitted)


def proper_seed():
    seeds=[1]
    for p in (5,11,17):
        seeds=[s*f for s in seeds for f in (1,p,p*p)]
    ds=sorted(seeds)[:-1]
    f=sum(ds)
    h=(5*11*17)**2
    steps=[1]
    for d in ds:
        steps.append(steps[-1] | (steps[-1]<<d))
    bits=steps[-1]
    # Symmetry gives the full middle once no further low missing bit occurs.
    missing=~bits & ((1<<(f//2+1))-1)
    c=missing.bit_length()
    packed=bits.to_bytes((f+8)//8,"little")
    previous=0
    gap=0
    for a in range(f+1):
        if packed[a//8]>>(a%8)&1:
            gap=max(gap,a-previous)
            previous=a
    assert (h,f,c,gap)==(874225,391536,476,5)
    return ds,steps,h,f,c,gap


def representation(digit, ds, steps):
    assert steps[-1]>>digit&1
    used=[]
    for i in range(len(ds)-1,-1,-1):
        if not (steps[i]>>digit&1):
            digit-=ds[i]
            used.append(ds[i])
    assert digit==0
    return used


def main():
    old_control()
    primes=[p for p in range(5,354) if prime(p) and p%3==2 and p!=251]+[383]
    assert len(primes)==36 and all(prime(p) and p%3==2 for p in primes)
    n=prod(p*p for p in primes)
    sigma=prod(p*p+p+1 for p in primes)
    e=sigma-2*n
    assert e>0 and gcd(n,sigma)==1 and all(
        (sigma//(p*p+p+1))*(p+1)<2*(n//p) for p in primes
    )
    ds,steps,h,f,c,gap=proper_seed()
    # Use each of the other prime bases twice, giving a chain of 67 cofactor divisors.
    chain=[1]
    for p in primes[3:]:
        chain.extend((chain[-1]*p,chain[-1]*p*p))
    assert len(chain)==67 and chain[-1]*h==n
    total=list(accumulate(f*a for a in chain))
    assert all(total[i-1]-2*c+1>=chain[i]*c for i in range(1,len(chain)))
    assert c<=e<=total[-1]-c
    target=e
    digits=[0]*len(chain)
    for i in range(len(chain)-1,0,-1):
        a=chain[i]
        low=max(0,-((total[i-1]-c-target)//a))
        high=min(f,(target-c)//a)
        # Retain the largest available digit, witnessed by a seed subset.
        assert low<=high
        segment=(steps[-1]>>low)&((1<<(high-low+1))-1)
        assert segment
        digits[i]=low+segment.bit_length()-1
        target-=a*digits[i]
        assert c<=target<=total[i-1]-c
    digits[0]=target
    omitted=[]
    output=["chain_index core_divisors"]
    for i,(a,digit) in enumerate(zip(chain,digits)):
        coins=representation(digit,ds,steps)
        if coins:
            output.append(str(i)+" "+" ".join(map(str,sorted(coins))))
        omitted.extend(a*d for d in coins)
    assert len(omitted)==len(set(omitted)) and sum(omitted)==e
    assert all(0<z<n and n%z==0 for z in omitted)
    path=Path(__file__).with_name("rough-primitive-square-omissions.tsv")
    path.write_text("\n".join(output)+"\n")
    print("rank",len(primes),"least",primes[0],"greatest",primes[-1],"N",n)
    print("excess",e,"all single-prime deletions deficient, gcd",gcd(n,sigma))
    print("proper seed",h,"total",f,"center edges",c,f-c,"maximum spacing",gap)
    print("distinct actual proper omissions",len(omitted),"occupied chain layers",len(output)-1,
          "certificate SHA256",sha256(path.read_bytes()).hexdigest())


if __name__=="__main__":
    main()
