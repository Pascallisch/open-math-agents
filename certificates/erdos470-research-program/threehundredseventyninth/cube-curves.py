"""Exact elimination of the normalized d=3 cube and square cases, with no height cutoff on the core."""
from math import isqrt, prod
from sympy import Poly, resultant, symbols

x,y,c = symbols('x y c')
V=x**3*y**2
S_V=(x**3+x*x+x+1)*(y*y+y+1)
T=S_V-V

def prime_divisors(n):
    """Factor a nonzero resultant coefficient by exact trial division."""
    n=abs(n)
    assert n
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        p=3 if p==2 else p+2
    if n>1:
        out.append(n)
    return out

def terminal_y(k,alpha,beta,px,value):
    # 2k y²+(2k x+alpha)y+(-6x²+beta x-value) = 0
    lin=2*k*px+alpha
    disc=lin*lin-8*k*(-6*px*px+beta*px-value)
    if disc < 0:
        return []
    root=isqrt(disc)
    if root*root!=disc:
        return []
    return [t//(4*k) for t in {-lin-root,-lin+root} if t%(4*k)==0 and t>0]

for k,alpha,beta in [(1,-24,26),(3,-12,18)]:
    F=(3*x*y+k)*(2*T-1)-2*(x+y-1)*(3*S_V-1)
    G=2*(k*y*y+k*x*y-3*x*x)+alpha*y+beta*x
    R=Poly(resultant(F,G-c,y),x)
    coeffs=[Poly(a,c) for a in R.all_coeffs()]
    print('K',k,'eliminant degree in x',R.degree(),'constant polynomial',coeffs[-1].as_expr())
    tested=roots=zero_constants=0
    solutions=[]
    for value in range(-416,417):
        rr=[int(a.eval(value)) for a in coeffs]
        assert any(rr)
        const=next(a for a in reversed(rr) if a)
        zero_constants+=int(rr[-1]==0)
        for px in prime_divisors(const):
            if px<13:
                continue
            tested+=1
            total=0
            for a in rr:
                total=total*px+a
            if total:
                continue
            roots+=1
            for py in terminal_y(k,alpha,beta,px,value):
                if not (px<2*py and py<2*px):
                    continue
                if F.subs({x:px,y:py})==0:
                    solutions.append((px,py,value))
    print('values',833,'zero constant terms',zero_constants,'prime divisors tested',tested,'integer x roots at prime x>=13',roots,'pairs',solutions)
    assert not solutions
