"""AE-P15 (Posca): terminal sum congruence + true size bound for two fresh terminals r<=s
on a fixed prefix G:  C(r+1)(s+1) = D r s + 157,  C=104 sigma(G), D=105 G, d=D-C.
Exact for ALL positive integers r<=s (no primality, any gap s-r)."""
import gmpy2
from gmpy2 import mpz, isqrt, gcd, invert, is_square

def sum_size_test(C, D, maxcand=10**6):
    """Return dict. status in {'abundant','excluded_by_sum','sum_window_tested','unresolved'}."""
    C=mpz(C); D=mpz(D); d=D-C
    if d<=0:
        return dict(status='abundant')     # d<=0: C(r+1)(s+1)-Drs >= C(r+s+1) > 157, impossible
    g=gcd(C,d)
    if 157%g:
        return dict(status='excluded_by_gcd',g=g)   # C*(r+s+1)=157 mod d needs gcd(C,d)|157
    dd=d//g
    K=C*D-157*d; assert K>0
    rmin=C//d+1; rmax=(C+isqrt(K))//d
    w=d*rmin-C; smax=(C*(rmin+1)-157)//w
    S=rmax+smax
    rho=((157//g)*invert(C//g,dd)-1)%dd
    out=dict(g=g,d=d,rmin=rmin,rmax=rmax,smax=smax,S=S,rho=rho,ncand=0,sols=[])
    if rho>S:
        out['status']='excluded_by_sum'; return out
    ncand=(S-rho)//dd+1; out['ncand']=int(ncand)
    if ncand>maxcand:
        out['status']='unresolved'; return out
    sig=rho
    while sig<=S:
        num=C*(sig+1)-157; assert num%d==0
        P=num//d; disc=sig*sig-4*P
        if disc>=0 and is_square(disc):
            q=isqrt(disc)
            if (sig-q)%2==0:
                r=(sig-q)//2; s=(sig+q)//2
                if r>=1 and C*(r+1)*(s+1)==D*r*s+157: out['sols'].append((int(r),int(s)))
        sig+=dd
    out['status']='sum_window_tested'; return out

def geo(t,a):
    t=mpz(t); return (t**(a+1)-1)//(t-1)
