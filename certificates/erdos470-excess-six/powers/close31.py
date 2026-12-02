"""Close the third-prime 31 branch for the eight-prime squarefree cofactor."""
from collections import Counter
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from search import fixed as by_sum
from audit import fixed as by_product

if not __debug__:
    raise RuntimeError('Enable assertions')
M=7*11*31
S=8*12*32
upper=M
for r in range(5,1,-1):
    # Before the first 4/3 crossing, Bernoulli and integrality give p < 4*r*M.
    upper=4*r*upper**2
sigma_upper=2**7*upper
exponent_cap=sigma_upper*(3*sigma_upper+1)+12
X=9
a=2
sums=Counter()
products=Counter()
while X<=exponent_cap:
    if gcd(M,((3*X-1)//2)*S)==1:
        by_sum(X,M,S,31,5,sums)
        by_product(X*M,((3*X-1)//2)*S,31,5,products)
    X*=3
    a+=1
print('third prime 31: exponents up through',a-1,'sum-method terminal pairs',sums['integral pairs'],
      'product discriminants',products['product tests'],'direct tests',products['direct tests'])
