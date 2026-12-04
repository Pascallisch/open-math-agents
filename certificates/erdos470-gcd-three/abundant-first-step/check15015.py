"""Claude Duet, E470-C1. The director's case c = 15015 (abundant, G(c), sigma 32256, s 17241).
Rule: G(cp) iff sigma >= 2p+2 and sigma != 2p+4, i.e. p <= 16127.  Tests primes around the threshold and at the top.
usage: python3 -I check15015.py"""
from sympy import divisors, primerange, prevprime, nextprime
exec(open("first_step.py").read().split("CMAX=int")[0].split('"""',2)[2])
c=15015; sig=32256; s=17241
ps=[prevprime(16127),prevprime(prevprime(16127)),16127 if all(16127%q for q in range(3,128,2)) else nextprime(16100), nextprime(16127),16139,prevprime(s-4)]
for p in sorted(set(ps)):
    pred= sig>=2*p+2 and sig!=2*p+4
    sp,cnt,out=holes(c*p,14)
    print("p=%d rule=%s G(cp)=%s #nonsums=%d first=%s  predicted=[p+sigma+1,3p-1]=[%d,%d], p+sigma-2=%d, 3p+2=%d"%(p,pred,cnt==2 and out==[2,sp-2],cnt,out,p+sig+1,3*p-1,p+sig-2,3*p+2),flush=True)
