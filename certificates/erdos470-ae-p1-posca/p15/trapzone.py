"""Countercontrol zone on the trap, a=1 (and 2): ratio S/d of the terminal window to the sum modulus as t leaves the deficiency floor."""
from seed import *
from p15lib import *
import gmpy2
from gmpy2 import mpz
for base,H,S in (("trap",H0,S0),("rank14",H14,S14)):
    A=104*S;B=105*H;d0=B-A;fl=B//d0
    print(base,"d0=%.4e"%float(d0),"floor B//d0=",fl, "theta=(fl+1)*d0-B=%.3e"%float((fl+1)*d0-B))
    for a in (1,2,3):
        worst=[]
        for k in range(0,16):
            for off in (0,):
                tau=10**k if k>0 else 1
                t=gmpy2.next_prime(fl+tau-1)
                G=H*t**a;V=geo(t,a);C=104*S*V;D=105*G;d=D-C
                if d<=0: worst.append((k,'abund'));continue
                K=C*D-157*d;rmin=C//d+1;rmax=(C+gmpy2.isqrt(K))//d;smax=(C*(rmin+1)-157)//(d*rmin-C)
                worst.append((k,"%.1e"%(float(rmax+smax)/float(d))))
        print(" a=%d  (log10 tau, S/d) at t=nextprime(floor+tau):"%a,worst)
