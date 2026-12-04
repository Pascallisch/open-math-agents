"""Independent finite character tables and rational rank bounds at excess 14."""
from fractions import Fraction as F
from math import gcd,prod
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jacobi22 import jacobi

def tab(D,period):
    return {d:[jacobi(D,(3**d-1)//2),jacobi(D,(3**d+1)//4)] for d in range(1,period,2)}

def main():
    cubic=tab(-399,18);square=tab(-21,12)
    assert [d for d in cubic if gcd(d,3)==1 and cubic[d]==[1,1]]==[1,17]
    assert [d for d in square if square[d]==[1,1]]==[1,11]
    assert jacobi(-399,41)==jacobi(-399,73)==-1
    assert jacobi(-21,67)==jacobi(-21,29)==-1
    for d in range(1,127,2):
        if d%18 in (1,17) and d%7:
            assert jacobi(-399,(27**d+1)//28)==jacobi(d,21)
    for d in range(1,43,2):
        v=(7**d-1)//6
        assert jacobi(-21,v)==jacobi(d,3)
    for p in [19,31,37,67]:
        for e in [4,10,16,22]:
            v=(p**(e+1)-1)//(p-1)
            assert jacobi(-21,v)==jacobi(-1,v)*jacobi(p,7)
    def limiting(p):return prod(F(t,t-1) for t in p)
    assert limiting([3,7,19,23,37])<2 and limiting([3,17,19,23,37])<2
    assert 2/(2-limiting([3,7,17,37]))==F(4608,205)
    assert 2/(2-limiting([3,7,17,19]))==F(2304,43)
    excess=[]
    for t in [37,43]:
        f=[(3,5),(7,6),(17,2),(19,2),(t,4)]
        n=prod(p**e for p,e in f);s=prod((p**(e+1)-1)//(p-1) for p,e in f)
        assert s>2*n+14
        excess.append(dict(t=t,h=n,sigma=s,excess=s-2*n))
    print(json.dumps(dict(cubic_table=cubic,square_table=square,corner_excesses=excess)))
if __name__=='__main__':main()
