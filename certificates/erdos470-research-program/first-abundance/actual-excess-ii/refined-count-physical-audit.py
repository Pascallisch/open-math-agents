from fractions import Fraction
from itertools import product
N=945
factors=[(3,3),(5,1),(7,1)]
div=sorted(3**i*5**j*7**k for i,j,k in product(range(4),range(2),range(2)))
sigma=sum(div); E=sigma-2*N
assert sigma==1920 and E==30 and len(div)==16
for p,_ in factors:
    assert sum(d for d in div if (N//p)%d==0)<2*N//p
r=Fraction(sigma,2*N); P=7
assert Fraction(2**(len(div)-1)) > N*r**(P+1)
proper=div[:-1]; sums={0}
for d in proper:sums|={s+d for s in sums}
assert 2 not in sums and 30 in sums and N+E-2 not in sums
assert 3-1==2 and 3 in proper and 1 in proper
print('N',N,'sigma',sigma,'E',E,'proper-subsets',2**len(proper),'range-size',N+E+1)
print('claimed lower bound', N*r**(P+1), 'verified')
print('actual sum 2 missing; signed 3−1=2; actual E represented')
