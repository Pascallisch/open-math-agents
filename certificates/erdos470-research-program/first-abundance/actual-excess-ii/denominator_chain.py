"""Rational endpoint audit and residue construction for the moving cutoff."""
from fractions import Fraction as F
from itertools import product


def endpoints(n):
    return (29*n+89)//90, (22*n)//45-1


minimum = 100000
start = F(29,90)+F(5,minimum)
small = F(5*19,minimum)*F(7,6)**2
two_back = F(22,45)*F(61,10000)
assert F(61,10000)**2 > F(1,9*3000)
jump = F(22,45)*F(32,minimum)*F(7,6)
assert start+small+two_back+jump < F(327,1000)
top = F(22,45)-F(10,minimum)
assert top > F(48878,100000)
assert (F(48878,100000)-F(327,1000))/5 > F(1,31)
print("scaled lower upper bound", start+small+two_back+jump, "upper lower bound", top)
print("worst bank width fraction >", (F(48878,100000)-F(327,1000))/5)
for c in (3,5):
    delta = F(0) if c == 3 else F(1,9)
    center = F(9,20*c)
    assert min(center-F(327,1000*c), F(48878,100000*c)-center)>F(1,200)
    fee = F(31,3*minimum)+F(1,2*minimum)
    assert F(29,100) < 2*center+delta-fee < 2*center+delta+fee < F(301,1000)
assert F(31,6*minimum)+F(1,minimum)<F(1,10000)
# Check the general digit step (2) with gaps in the low residue representatives.
for q,h,left,right in product((3,5,7), range(1,4), (4,8), (18,25)):
    reps = {r:r+q*((r+2)%3) for r in range(q)}
    C=max(reps.values())
    f=q**h
    low=f*left+C*(f-1)//(q-1)
    for target in range(low, f*right+1):
        rest=target
        digits=[]
        for _ in range(h):
            v=reps[rest%q]
            digits.append(v)
            rest=(rest-v)//q
        assert left<=rest<=right
        assert rest*f+sum(d*q**j for j,d in enumerate(digits))==target
print("sparse lower-level residue construction verified at 36 block and interval choices")
# Exercise a chain whose later primes are strictly outside the static m/31.
for m,c in ((3**5*5**4,3),(9*5**6,5)):
    M=m
    L,R=endpoints(m//c)
    n=m//c
    prev_banks=[]
    chain=[(7,2),(10007,2),(11,1),(10009,1),(1000003,1)]
    case=[]
    for q,t in chain:
        assert q<=M//31 and all(q%d for d in range(2,int(q**0.5)+1))
        if 31*q<=m:
            d=45
            while d<6*(q+2):
                d*=3 if (n//d)%3==0 else 5
            a,b=endpoints(d)
            assert n%d==0 and b-a+1>=q and b<=19*q
            C=19*q
            case.append("base")
        elif 31*q<=prev_banks[-1][0]:
            C=prev_banks[-1][2]
            case.append("two-back")
        else:
            C=R
            case.append("immediate")
        prev_banks.append((M,L,R))
        Q=M*q**t
        L=q**t*L+C*((q**t-1)//(q-1))
        R=q**t*R
        assert c*L<F(327,1000)*Q and c*R>F(48878,100000)*Q and 31*(R-L)>Q
        if q*31>m:
            delta=Q//9 if c==5 else 0
            level=Q//q
            center=F(9*Q,20*c)
            ell=round((3*center+delta)/level)
            for b in (1,3,q-1):
                residue=(-ell*pow(b,-1,q))%q
                mid=F(ell*level-delta,3)
                i=residue+q*round((mid-residue)/q)
                j=ell*level-2*i
                assert L<=i<=R and L<=j-delta<=R
                assert ((2+b*level)*i+j)%Q==0
        M=Q
    print("chain",m,"ending modulus",M,"suppliers",case)
