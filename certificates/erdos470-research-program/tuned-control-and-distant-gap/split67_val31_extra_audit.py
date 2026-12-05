"""Independent exact audit of director's tuned r=67 control. Requires sympy."""
import ast
from math import gcd, prod, isqrt
from pathlib import Path
from sympy import factorint, kronecker_symbol
path = Path(__file__).with_name('split67_abundant_tuned.py')
module = ast.parse(path.read_text())
P = ast.literal_eval(next(n.value for n in module.body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) == 'P'))[:-1]
q = 8127131534490562204311272632123913
Q = q*q+q+1

def trial_prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def pocklington(n, factors):
    """factors are already proven prime; the full multiplicities divide n−1."""
    F=prod(p**e for p,e in factors)
    assert (n-1)%F==0 and F*F>n and pow(2,n-1,n)==1
    assert all(gcd(pow(2,(n-1)//p,n)-1,n)==1 for p,e in factors)

small1=8290954249
small2=31978197731567
assert trial_prime(small1) and trial_prime(small2)
pocklington(q,[(small1,1),(small2,1)])
pocklington(Q,[(2,1),(q,1)])
assert Q==66050266978910920276334040396709612395692685066840057186586018555483
assert all(trial_prime(p) for p in P)
outputs=set()
for p in P:
    n=p*p+p+1
    fs=factorint(n)
    assert prod(int(l)**e for l,e in fs.items())==n
    assert all(trial_prime(int(l)) for l in fs)
    outputs.update(int(l) for l in fs)
outputs.update((17,Q))
assert all(kronecker_symbol(-5159,l)==1 for l in outputs)
x0=prod(P); S0=prod(p*p+p+1 for p in P)
x=x0*q; t=67*x*x; sigma=68*S0*Q
R=64*sigma-77*t-1
assert gcd(t,1155)==gcd(t,sigma)==1 and R>0
assert R%(3**32*5*7*11*512*67*13*19*31*83*97)==0 and (77*x*x-1)%68==0

def val3(n):
    k=0
    while n%3==0:n//=3;k+=1
    return k
assert val3(sigma)==val3(77*t+1)==31
A=4352*S0%67
roots=[z for z in range(67) if (A*(z*z+z+1)-1)%67==0]
assert A==4 and roots==[23,43] and q%67==23 and R%67==0
print('Pocklington chain, splitting, exact congruences, gcd, abundance: PASS')
print('prefix bases, output primes, 3-valuations:',len(P),len(outputs),31)
print('R mod67, q mod67, allowable q mod67:',R%67,q%67,roots)
