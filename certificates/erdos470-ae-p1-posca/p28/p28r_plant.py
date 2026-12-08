"""Valid plant iff delta >= p^(a-1) j(p)//Kbad (the bound a real solution satisfies).
Planted controls for p28r_hg.cover: K replaced by delta*Q where delta = (6D p_pl - N0) stripped of 6D-primes
and of factors < 1e6, Q a random prime. The certified HG cover must report p_pl in gcd_hits."""
import sys, json, random
sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime, gcd
from p28r_hg import cover, strip
from p28r_K import Kba
from core1 import A_of
random.seed(28)
b,a=int(sys.argv[1]),int(sys.argv[2])
A,s,D=A_of(b); K,N0=Kba(A,s,D,a); pc=-(-2*A//D)
out=[]
r0=cover(b,a); pmax=r0['p_range'][1]; span=pmax-pc
offs=[o for o in {2*10**5, span//10**6, span//1000, span//2, span-10} if 10**5<=o<=span]
for off in sorted(offs):
    p=pc+off
    x=abs(6*D*p-N0); _,d=strip(x,6*D)
    Q=next_prime(mpz(random.randrange(10**150,10**151)))
    r=cover(b,a,plant=d*Q)
    g1=gcd(D,s*(s+6)); Kb,_=strip(d*Q,6*g1); need=(p**(a-1)*(D*p-2*A))//Kb
    out.append(dict(b=b,a=a,valid_plant=bool(d>=need),offset=int(off),p_planted=int(p),delta_digits=len(str(d)),found=int(p) in r['gcd_hits'],gcd_hits=r['gcd_hits'],intervals=r['hg_intervals']))
    print(json.dumps(out[-1]),flush=True)
