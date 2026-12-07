"""Close every legal offset 72..168 using the R364 engine and complete small census."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, gcd, prod
from pathlib import Path
import runpy
import sys

here = Path(__file__).resolve().parent
r364 = here.parent / 'threehundredsixtyfourth'
sys.argv[1:] = ['1000000000']
base = runpy.run_path(str(r364 / 'first-excess-recovery.py'))
Apoly = base['A']

menus = 0
for k in range(72,169,12):
    eligible = [c for c in (-2,2,4,8) if gcd(k+c,105)==1]
    triples = tuple(combinations(eligible,3))
    for triple in triples:
        assert base['run'](tuple(k+c for c in triple), Apoly+k//2)==0
        menus += 1
    print('offset',k,'closed; admissible menus',len(triples),flush=True)
assert menus==13

lines=(here/'small-cores-168.out').read_text().splitlines()
assert lines.pop(0) == 'bound 1000000000, odd multiples 4761905, raw deficiency six 315 1155 815634435'
small_menus=0
for row in lines:
    _, a, _, k, _, *bases = row.split()
    a, k, bases = int(a), int(k), tuple(map(int,bases))
    assert 0<=k<=168
    if k<72 or k%12: continue
    for triple in combinations(bases,3):
        small_menus+=1
        for heights in product(range(1,6),repeat=3):
            h=a+k//2
            factors=tuple(zip(triple,heights))
            w=prod(p**e for p,e in factors)
            def index(saturate):
                return F(a-3,a)*prod(
                    F(p,p-1) if saturate and e==5 else F(p**(e+1)-1,p**e*(p-1))
                    for p,e in factors)
            il, iu = index(False),index(True)
            assert 0<il<=iu<1
            l,u=1/(1-il),1/(1-iu)
            eta=F(h,a*w)
            assert 0<eta<1
            lo1=l*(1-eta)
            hi1=u if 5 in heights else lo1
            assert floor(hi1)<ceil(lo1),(a,k,triple,heights,'one',lo1,hi1)
            assert floor(u)<ceil(l-1/l-eta),(a,k,triple,heights,'repeat',l,u)
        print('small core',a,'offset',k,'triple',triple,'closed both terminal intervals',flush=True)
assert small_menus==10
print('exact interval counts:',250*menus,'symbolic and',250*small_menus,'small-core')
