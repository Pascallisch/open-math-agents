"""Project the two exact symmetric-product identities modulo small integers."""
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from residual_a import LOW,HIGH,primes

MODULI=(32,27,25,49,11)
MASK=[]
for q in MODULI:
    allowed=bytearray(q*q)
    units=[n for n in range(q) if gcd(n,q)==1]
    for u,v,w in combinations_with_replacement(units,3):
        allowed[(u*v*w%q)*q+(u+1)*(v+1)*(w+1)%q]=1
    MASK.append(allowed)


def generate(outpath,low=LOW,high=HIGH):
    stats=Counter();buf=bytearray();tiny=13*17*19*23*29*31*37*41*43*47*53*59*61
    # Each row is an arithmetic progression in both R and H=(2CR+E)/B.
    # R=zwt and H=(z+1)(w+1)(t+1), so each modulus check is necessary.
    with open(outpath,'wb') as out:
        for x,d,j,c,b,e,R,step,n in primes(low,high):
            V,r=divmod(2*c*R+e,b);assert not r
            inc,r=divmod(2*c*step,b);assert not r
            stats['rows']+=1;stats['products']+=n
            for i in range(n):
                if (MASK[0][(R%32)*32+V%32] and MASK[1][(R%27)*27+V%27]
                        and MASK[2][(R%25)*25+V%25] and MASK[3][(R%49)*49+V%49]
                        and MASK[4][(R%11)*11+V%11] and gcd(R,tiny)==1):
                    buf+=R.to_bytes(16,'little');stats['retained']+=1
                R+=step;V+=inc
            if len(buf)>1<<20:out.write(buf);buf.clear()
        out.write(buf)
    if (low,high)==(LOW,HIGH):
        assert (stats['rows'],stats['products'],stats['retained'])==(418288,29530313,824637)
    print(stats,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    generate(sys.argv[1],*map(int,sys.argv[2:]))
