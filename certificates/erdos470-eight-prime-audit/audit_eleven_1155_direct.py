"""Direct p,q,r traversal with no input frontier file for the upper 1155 family."""
from bisect import bisect_left,bisect_right
from collections import Counter
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_eleven_1155_upper import covers,prime_list

PRIMES=prime_list(200000)

def visit(block,counts):
    m=1155*prod(block);s=2304*prod(p+1 for p in block);d=2*m-s;r=7-len(block)
    assert d>0
    counts[len(block),'all']+=1
    if covers(block):
        counts[len(block),'covered']+=1;return
    if len(block)>=3:
        counts['unresolved']+=1
        if counts['unresolved']<30:print('extra',block,flush=True)
        return
    lo=max(block[-1]+1,s//d+1);hi=(2*r*m)//d
    assert hi<PRIMES[-1]
    for x in PRIMES[bisect_left(PRIMES,lo):bisect_right(PRIMES,hi)]:
        if s*(x+1)**r<=2*m*x**r:break
        visit(block+(x,),counts)

if __name__=='__main__':
    counts=Counter()
    for p in PRIMES[bisect_left(PRIMES,1153):bisect_right(PRIMES,2297)]:visit((p,),counts)
    print(dict(counts));assert not counts['unresolved']
