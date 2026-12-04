"""Prime certificate helper from Team Existence's rational_outer_pair_finish.py."""
from functools import lru_cache
from math import prod,gcd
from sympy import factorint,isprime

@lru_cache(None)
def prime_certificate(n):
    if n<2**64:return dict(n=str(n),method='MR64') if isprime(n) else None
    if not isprime(n):return None
    F={int(q):int(e) for q,e in factorint(n-1).items()};assert prod(q**e for q,e in F.items())==n-1
    sub={};witness={}
    for q in F:
        sub[q]=prime_certificate(q);assert sub[q] is not None
        a=2
        while pow(a,n-1,n)!=1 or gcd(pow(a,(n-1)//q,n)-1,n)!=1:a+=1
        witness[q]=a
    return dict(n=str(n),method='Pocklington',n_minus_one=F,witness=witness,factor_certs=sub)
