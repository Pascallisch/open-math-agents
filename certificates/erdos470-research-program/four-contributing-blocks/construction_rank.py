"""Exact rank and minimum-size tests for Team Existence's residue-class construction."""
from math import isqrt,prod

def prime_list(top):
    flags=bytearray([1])*(top+1)
    flags[:2]=b'\0\0'
    for p in range(2,isqrt(top)+1):
        if flags[p]:
            flags[p*p::p]=bytes((top-p*p)//p+1)
    return [p for p in range(2,top+1) if flags[p]]

def main():
    primes=prime_list(5_000_000)
    for m in (6,10):
        scale=1<<160
        low=high=scale
        cls=[p for p in primes if p%m==1]
        crossing=None
        for rank,p in enumerate(cls,1):
            low=low*(p+1)//p
            high=(high*(p+1)+p-1)//p
            if low>2*scale:
                crossing=rank
                break
            assert high<2*scale
        if crossing:
            rank=crossing
            while pow(2,rank,m)!=2%m:
                rank+=1
            n=prod(cls[:rank])
            print('modulus',m,'first abundant rank',crossing,'last prime',cls[crossing-1],'first permitted rank',rank,'minimum digits',len(str(n)))
        else:
            rank=len(cls)+1
            while pow(2,rank,m)!=2%m:
                rank+=1
            # Count minimum decimal digits by a product of powers of ten below each prime.
            guaranteed=1+sum(len(str(p))-1 for p in cls)+(rank-len(cls))*(len(str(cls[-1]))-1)
            print('modulus',m,'primes checked',len(cls),'last prime',cls[-1],'first possible permitted rank',rank,'minimum digits at least',guaranteed,'index strictly below', (1000000*high+scale-1)//scale,'/1000000')
if __name__=='__main__':
    main()
