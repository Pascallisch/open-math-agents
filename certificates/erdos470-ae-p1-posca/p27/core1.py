"""d=6 physical core P=V x^b M (M: new prime powers). One-new-prime and prime-square solves."""
from math import prod, isqrt
import gmpy2
from gmpy2 import mpz
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
x=mpz(88494327859513)
Vn=mpz(prod(p**e for p,e in V)); sV=mpz(prod((p**(e+1)-1)//(p-1) for p,e in V))
def A_of(b):
    A=Vn*x**b; s=sV*((x**(b+1)-1)//(x-1)); return A,s,2*A-s
if __name__=='__main__':
    A,s,D=A_of(1)
    print('H digits',len(str(A)),'d_H=',D,'T_H=',float(2*A/D))
    import json; out=[]
    for b in range(1,401):
        A,s,D=A_of(b)
        assert D>0
        # M=p: D p = s+6
        if (s+6)%D==0:
            p=(s+6)//D; out.append(('p',b,int(p),bool(gmpy2.is_prime(p))))
        # M=p^2: s(p^2+p+1)=2A p^2-6  -> D p^2 - s p - (s+6)=0
        disc=s*s+4*D*(s+6); r=isqrt(int(disc))
        if r*r==disc and (s+r)%(2*D)==0: out.append(('p^2',b,int((s+r)//(2*D))))
        # M=p^3: D p^3 - s p^2 - s p - (s+6)=0 ; check integer root near T
        T=s/D  # approx
        p0=int(gmpy2.mpfr(s,400)/D)
        for p in range(p0-3,p0+6):
            for e in range(3,201):
                val=D*mpz(p)**e - s*sum(mpz(p)**i for i in range(e)) - 6
                if val==0: out.append((f'p^{e}',b,p))
    print('one-prime-power solutions for b<=400:',out)
    # residues to report for b=1
    A,s,D=A_of(1); print('b=1: (s+6) mod D =',(s+6)%D)
