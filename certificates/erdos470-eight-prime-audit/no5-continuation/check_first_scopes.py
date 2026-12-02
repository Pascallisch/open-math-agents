"""Count admissible first primes at each separately credited coverage cutoff."""
from math import gcd,isqrt
from pathlib import Path
import re

def main():
    assert __debug__
    flags=bytearray([1])*160000;flags[:2]=bytes(2)
    for a in range(2,isqrt(len(flags)-1)+1):
        if flags[a]:flags[a*a::a]=bytes((len(flags)-1-a*a)//a+1)
    base={p for p in range(105667,160000) if flags[p] and gcd(p+1,16588957)==1}
    after_desk={p for p in base if p<120000}
    after_strips={p for p in after_desk if p<112000}
    logs=(Path(__file__).with_name('selected-eight.log')).read_text().splitlines()
    singles=set();pairs=0
    for line in logs:
        m=re.search(r'^p (\d+) q .*? eligible pairs (\d+) ',line);assert m and line.endswith('odd completions 0')
        p,n=map(int,m.groups());assert p not in singles;singles.add(p);pairs+=n
    assert singles==({p for p in after_strips if 110900<=p<=110999}|{111977})
    survivors=after_strips-singles
    assert (len(base),len(after_desk),len(after_strips),len(survivors),max(survivors),pairs)==(2821,751,338,330,111973,1396811)
    print('Previous complete cutoff p<160000',len(base))
    print('Dcz000 net exclusions [120000,160000)',len(base-after_desk),'remaining',len(after_desk))
    print('Continuation [112000,120000)',len(after_desk-after_strips),'remaining',len(after_strips))
    print('Disjoint complete p',sorted(singles),'full p,q pairs',pairs,'remaining',len(survivors),'largest',max(survivors))
    print('The separate high-q exclusion restricts q for all 338 p above.')

if __name__=='__main__':main()
