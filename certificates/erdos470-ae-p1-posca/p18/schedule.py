"""AE-P18: a uniform, a-priori certified Howgrave-Graham schedule on the a=1 trap floor.
t = fl + tau, fl = B//d0, 1 <= tau <= TAU.  C = A(t+1), D = B t, d = d0 t - A = theta + d0 (tau-1), K = C D - 157 d.
Lattice (per t, per x-interval [B_i, B_{i+1}]): rows K^{m-i} f^i (i<m), z^j f^m (j<n-m), f = z + e mod K,
triangular with det = K^{m(m+1)/2} X^{n(n-1)/2}.  LLL: ||b1||^2 <= 2^{(n-1)/2} det^{2/n}.
Sufficient (exact integer) condition for the Howgrave-Graham certificate n||b1||^2 < B_i^{2m}:
   n^n 2^{n(n-1)/2} K^{m(m+1)} X^{n(n-1)} < B_i^{2mn}
using K <= Kmax = K(TAU) and X <= (B_{i+1}-B_i)/(2 theta) + 2 (d >= theta)."""
import sys, json, math
from seed import *
from gmpy2 import mpz, isqrt
A=104*S0; B=105*H0; d0=B-A; fl=B//d0; theta=d0*(fl+1)-B
TAU=int(sys.argv[1]) if len(sys.argv)>1 else 10**8
NBF=int(sys.argv[2]) if len(sys.argv)>2 else 2*10**6
def Kof(tau):
    t=fl+tau; C=A*(t+1); D=B*t; d=D-C; return C*D-157*d, d
Kmax,_=Kof(TAU); assert all(Kof(x)[0]<=Kmax for x in (1,2,3,TAU//2,TAU))
# K increasing in tau: dK/dtau = A*(2C+d) + C*d0 - 157 d0 > 0 (all terms positive, C>157)
dmin=Kof(1)[1]; assert dmin==theta+d0 and theta>0  # d(tau)=theta+d0*tau >= dmin for tau>=1
xmax=isqrt(Kmax)+1
def ok(Bi,Bj,m,n):
    X=(Bj-Bi)//(2*dmin)+3
    lhs=mpz(n)**n * mpz(2)**(n*(n-1)//2) * Kmax**(m*(m+1)) * X**(n*(n-1))
    return lhs < Bi**(2*m*n)
def lg(x): return math.log2(int(x)) if x>0 else 0
def fast(Bi,Bj,m,n):  # float pre-screen
    X=(Bj-Bi)/(2*float(dmin))+3
    return n*math.log2(n)+n*(n-1)/2+m*(m+1)*lg(Kmax)+n*(n-1)*math.log2(X) < 2*m*n*lg(Bi)-1
sched=[]; Bi=dmin*NBF
NMAX=int(sys.argv[3]) if len(sys.argv)>3 else 81
MS=[(m,n) for m in range(1,41) for n in range(m+1,NMAX+1)]
while Bi<xmax:
    # largest ratio (in log2 steps of 1/16 bit... use bisection on exponent)
    best=None
    for (m,n) in MS:
        lo,hi=0.0,float(lg(xmax)-lg(Bi))+1
        if not fast(Bi,Bi+1,m,n): continue
        for _ in range(60):
            mid=(lo+hi)/2
            Bj=Bi+mpz(int(2**(lg(Bi)+mid)))-Bi if False else mpz(int(round(2**(lg(Bi)+mid))))
            if fast(Bi,Bj,m,n): lo=mid
            else: hi=mid
        Bj=min(mpz(int(2**(lg(Bi)+lo*0.999))),xmax)
        if Bj<=Bi: continue
        if best is None or Bj>best[0] or (Bj==best[0] and n<best[2]): best=(Bj,m,n)
    assert best, ("no lattice", lg(Bi))
    Bj,m,n=best
    assert ok(Bi,Bj,m,n), "exact check failed"
    sched.append(dict(B_lo=int(Bi),B_hi=int(Bj),m=m,n=n,log2_Blo=round(lg(Bi),2),log2_Bhi=round(lg(Bj),2)))
    print(len(sched),'x in [2^%.2f, 2^%.2f]'%(lg(Bi),lg(Bj)),'m=%d n=%d'%(m,n),flush=True)
    Bi=Bj
print('TAU',TAU,'theta',theta,'dmin',dmin,'log_Kmax(dmin)=%.4f'%(lg(dmin)/lg(Kmax)),'intervals',len(sched),'covers x in [theta*NBF, sqrt(Kmax)]')
json.dump(dict(TAU=TAU,NBF=NBF,fl=int(fl),theta=int(theta),dmin=int(dmin),Kmax=int(Kmax),schedule=sched),open(f'schedule_tau{TAU}_n{NMAX}.json','w'))
