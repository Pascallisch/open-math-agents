# Structured progression: A = M*q with M=1485, q = 1429 + 1485*t prime (so q == -56 mod 495 and gcd(A,sigma A) divisible by 495).
import sys, math
sys.path.insert(0,'.')
from bank import divisors,bank
from holes import hole_list
from cert import is_prime
M=1485; dsM,_=divisors(M); sM=sum(dsM)
t0=int(sys.argv[1]); t1=int(sys.argv[2])
for t in range(t0,t1):
    q=1429+1485*t
    if not is_prime(q): continue
    A=M*q; sA=sM*(q+1); T=sA-A
    dA,_=divisors(A); hs=set(hole_list(bank(dA[:-1]),T))
    g=math.gcd(A,sA)
    full=[h for h in divisors(g)[0] if h>1 and all(h*tt not in hs for tt in range(T//h+1))]
    low=[x for x in hs if 2*x<T]; H=max(low) if low else 0
    C=A//5; u=sum(divisors(C)[0]); D=2*A-sA; E=u-5*D
    print('t',t,'q',q,'deficient',sA<2*A,'gcd',g,'full-lattice h',full,'E',E,'H',H,'E>H',E>H,flush=True)
