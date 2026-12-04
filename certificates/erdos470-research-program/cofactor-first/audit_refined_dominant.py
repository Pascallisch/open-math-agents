"""Replay every exponent-class removal independently by geometric summation."""
import json,sys
from math import isqrt,lcm
from pathlib import Path
root=Path(__file__).resolve().parent
def sigma_pair(q,e,t):
    # Return q^(e+1) and its e+1-term geometric sum by doubling.
    def block(n):
        if not n:return 1%t,0
        k,v=block(n//2);r=k*k%t;w=v*(1+k)%t
        return (r*q%t,(w+r)%t) if n%2 else (r,w)
    return block(e+1)
def prime(t):return all(t%i for i in range(2,isqrt(t)+1))
def verify(cap):
    src=json.loads((root/f'dominant-whole-exponents-{cap}-5040.json').read_text())
    ref=json.loads((root/f'refined-dominant-{cap}-10000-cpp.json').read_text())
    assert not ref['remaining']
    rs={r['q']:r for r in ref['records']};assert set(rs)=={t[0] for t in src['survivors']}
    tested=0
    for q,n,k0 in src['survivors']:
        # Recover the full surviving residues using a streamed recurrence for each modulus.
        mask=set(range(1,5040,2))
        for t in src['moduli']:
            if q%t==1 and t!=16 and 5040%t:continue
            good={2*j*j%t for j in range(t) if t!=16 or j%2}
            s=1;bad=[]
            for e in range(5040):
                if e in mask and (s-2*q)%t not in good:bad.append(e)
                s=(1+s*q)%t
            assert s==1;mask.difference_update(bad)
        assert len(mask)==n and min(mask)==k0
        cert=rs[q]['exclusions'];period=lcm(*(z['period'] for z in cert))
        left={r+j*5040 for r in mask for j in range(period//5040)}
        for z in cert:
            r,M,t=z['residue'],z['period'],z['prime'];assert prime(t) and M%5040==0
            power,total=sigma_pair(q,M-1,t)
            s=sigma_pair(q,r,t)[1]
            assert (q%t==0 and s==1) or (power==1 and total==0)
            assert (s-2*q)%t not in {2*j*j%t for j in range(t)}
            left.difference_update(range(r,period,M));tested+=1
        assert not left
    print(len(rs),tested,'all residue classes certified')
if __name__=='__main__':verify(int(sys.argv[1]))
