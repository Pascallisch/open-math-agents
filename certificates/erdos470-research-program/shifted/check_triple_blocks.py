"""Independent all-exponent check for the smooth-output triples {3,t,19}."""
from fractions import Fraction as F
from itertools import product,permutations
from math import isqrt,prod

def prime(n):
    return n>=2 and (n==2 or n%2 and all(n%d for d in range(3,isqrt(n)+1,2)))

def exp_upper(x):
    return 1+x+x*x/(2*(1-x/3))

def powers(p,limit):
    out=[1]
    while out[-1]*p<=limit:
        out.append(out[-1]*p)
    return out

def linear(t,limit):
    pool=[2*m for m in powers(2,limit//2)]
    for r in (3,t,19):
        pool=[n*f for n in pool for f in powers(r,limit//n)]
    return sorted(m-1 for m in pool if m-1 not in (3,t,19) and prime(m-1))

def smooth(m,alphabet):
    for p in alphabet:
        while m%p==0:
            m//=p
    return m==1

for t in (7,13):
    S=(2,3,t,19)
    e_menu=sorted({(d-1) for r in S for d in range(2,r) if (r-1)%d==0} | {1})
    pool=linear(t,10**8)
    extras=set()
    for a,b,c in product(range(2),range(14),range(14)):
        m=3**a*t**b*19**c
        x=isqrt(4*m-3)
        q=(x-1)//2
        if x*x==4*m-3 and q not in S and prime(q):
            extras.add(q)
    if t==13:
        for i in range(1,11):
            q=isqrt(2*13**i-1)
            if q*q==2*13**i-1 and prime(q) and smooth(q+1,S):
                extras.add(q)
    possibilities = {q:[e for e in e_menu if smooth((q**(e+1)-1)//(q-1),S)] for q in extras}
    assert possibilities == ({11:[1,2]} if t==7 else {5:[1,3],7:[1,2]})
    linear_log_tail=2*F(1,10**4)*F(5,2)*F(5,2)*F(5,3)*F(4,3)
    nonlinear_log_tail=4*(F(2,5)**14+F(1,4)**14)/((1-F(2,5))*(1-F(1,4)))
    if t==13:
        nonlinear_log_tail+=2*F(1,3)**11/(1-F(1,3))
    tail=exp_upper(linear_log_tail+nonlinear_log_tail)
    def index(p):
        e=max(possibilities.get(p,[1]))
        return F(p**(e+1)-1,(p-1)*p**e)
    cap=prod(index(p) for p in pool)*tail
    forced=[p for p in pool if cap/index(p)<2]
    print(t,'e-menu',e_menu,'extras',possibilities,'finite bases',len(pool),'cap',float(cap))
    print('forced',forced)
    if t==7:
        assert all(p in forced for p in (5,11,31,41,71))
        matrix=[]
        for p in (11,31,41,71):
            # Map into the order-five subgroup; any generator suffices.
            root=next(j for j in range(2,p) if pow(j,5,p)==1)
            index5={pow(root,j,p):j for j in range(5)}
            matrix.append([index5[pow(q,(p-1)//5,p)] for q in S])
        det=0
        for perm in permutations(range(4)):
            inversions=sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
            det+=(-1)**inversions*prod(matrix[i][perm[i]] for i in range(4))
        assert det%5
        assert [e for e in e_menu if smooth((5**(e+1)-1)//4,S)]==[1]
        print('quintic rows',matrix,'det mod 5',det%5)
    else:
        assert all(p in forced for p in (5,7,11))
        # All 15 nonsquare classes incur excessive loss.
        worst=F(0)
        for v in product(range(2),repeat=4):
            if not any(v):
                continue
            a=prod(q**u for q,u in zip(S,v))
            remaining=prod(index(p) for p in pool if pow(a,(p-1)//2,p)==1)*tail
            worst=max(worst,remaining)
        assert worst<2
        print('largest nonsquare-class cap',float(worst))
