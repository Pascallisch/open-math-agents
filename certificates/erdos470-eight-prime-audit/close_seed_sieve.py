"""Sieve every prime triple allowing a remaining low excess in the cluster."""
from collections import Counter
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from close_seed_profile import M,S,HIGH,generic_profiles,small_prime_table,pair,small_x_cases,profile_extends

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    profile_extends()
    start=M+2000;assert start%2
    size=1<<19
    st=Counter();base=small_prime_table(isqrt(HIGH+24))
    all_patterns=generic_profiles()
    patterns={k:f for k,f in all_patterns.items() if f}
    pending=[]
    for a,b in all_patterns:
        for x,excesses in small_x_cases(a,b):
            st["buffer_triples"]+=1
            for e in excesses:
                st["buffer_exceptions"]+=1
                v=M*x*(x+a)*(x+b);s=S*(x+1)*(x+a+1)*(x+b+1)
                if pair(v,s,x+b,e,st):pending.append((x,a,b,e))
    for block in range(start,HIGH+1,2*size):
        count=min(size,(HIGH-block)//2+1)
        end=count+12
        primes=bytearray(b'\1')*end
        for prime in base:
            multiple=max(prime*prime,((block+prime-1)//prime)*prime)
            if not multiple%2:multiple+=prime
            offset=(multiple-block)//2
            if offset<end:primes[offset::prime]=bytes((end-offset-1)//prime+1)
        bits=int.from_bytes(primes,'little')
        for (a,b),residues in patterns.items():
            active=(bits & bits>>(4*a) & bits>>(4*b)).to_bytes(end,'little')
            pos=active.find(b'\1',0,count)
            while pos>=0:
                x=block+2*pos
                for k,c in residues.get(x%36,()):
                    e=k*x+c
                    v=M*x*(x+a)*(x+b);s=S*(x+1)*(x+a+1)*(x+b+1)
                    st['exceptions']+=1
                    if pair(v,s,x+b,e,st):
                        pending.append((x,a,b,e));print('pending',pending[-1],flush=True)
                pos=active.find(b'\1',pos+1,count)
        if (block-start)//(2*size)%40==0:print(block,st,'pending',len(pending),flush=True)
    print('FINAL',st,'pending',pending,flush=True)
    assert not pending
    assert (st["buffer_triples"],st["buffer_exceptions"],st["exceptions"],st["direct"],st["discriminants"])==(49,1,287563,19174,1077)
