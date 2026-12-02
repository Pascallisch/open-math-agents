"""Verify the scalar bounds in the moderate outer-prime gap at the fixed seed."""
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from close_seed_profile import DIVS,H,HIGH,LOW,M,S,T,small_prime


def verify():
    L=M+3
    delta=2*L-1
    zmax=HIGH+M-11
    holes=[e for (_,i),(j,_) in zip(H,H[1:]) for e in range(i+1,j)]
    assert len(holes)==9
    assert all(not (12<=b-a<=M-11) for a,b in combinations(holes,2))
    # [M+3,S-3] attaches to [x+3,x+M-9] for all x in the region.
    assert HIGH+3<=S-2 and LOW+M-9>=M+3
    assert all(e%36 not in (6,30) for e in holes if e<L)
    assert S==2*M-6 and S-delta==-11
    # Proper divisors of M, used for layered copies, have gap two.
    running=gap=0
    for d in DIVS[:-1]:
        gap=max(gap,d-running);running+=d
    assert (running,gap)==(T,2)
    # After xP minus its singleton, the cost of yP,zP minus their
    # singletons is <=3z for either layer. Their first costs are fully
    # absorbed by the already-completed x layer.
    assert T*LOW>=3*zmax+11
    # Delayed Mx,My,Mz fit once all three singleton P layers are present.
    assert 2*T*LOW>=6*zmax+delta-S
    # A full singleton layer has sum S times its scale. Since x<=S,
    # 2xy<=S(y+z), and S(1+x) pays the interval margin.
    assert HIGH<=S and S*(1+LOW)>=delta
    # After xyP the two larger pair layers can be appended immediately.
    assert T*LOW>=2*zmax
    # Delay Mxy,Mxz,Myz until all three pair P layers have been inserted.
    # T(xy+xz) >= 6yz since x/y >= LOW/zmax.
    assert T*LOW>=6*zmax
    # The full pair layers pay for xyzP by S(1/x+1/y+1/z)>=2.
    assert 3*S>=2*zmax
    # The minimum possible deficient v=Mxyz uses monotonicity of the
    # abundancy ratio. The next prime after LOW is M+26.
    assert all(not small_prime(n) for n in range(LOW+2,M+26,2))
    assert 2*M*LOW*(M+26)**2-S*(LOW+1)*(M+27)**2>=30
    # W>=6v/7. Then the gap-six interleaving cap is >=v/4.
    vmin=M*LOW**3
    assert (7*(S-M)-6*M)*vmin >=7*M*delta
    assert vmin>=84 and 30>=4*4
    print('The outer range 12 <= z-x <=',M-11,'is excluded.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    verify()
