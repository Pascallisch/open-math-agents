"""Literal arithmetic controls; the sampled products are not the tuned abundant sequence."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, prod, isqrt

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

def progression(residue,modulus,start,count):
    p=start+(residue-start)%modulus
    out=[]
    while len(out)<count:
        if prime(p):
            out.append(p)
        p+=modulus
    return out

def S(p,e):
    return (p**(e+1)-1)//(p-1)

cnt=0
for K in (1,2,3,5,8,9,15,16,21,35,77):
    h=lcm(3,K)
    P,*tail=progression(-1,h,50,7)
    for e in (2,8,26):
        N=P*prod(p**e for p in tail)
        sig=(P+1)*prod(S(p,e) for p in tail)
        assert (sig-2*N-2)%K==0 and gcd(N,sig)==1
        for p in tail:
            Ie=F(S(p,e),p**e); Iprev=F(S(p,e-1),p**(e-1))
            assert Ie-Iprev==F(1,p**e) and Ie<F(3,2)
        cnt+=1

# The optional cubic progression has separate residues for unitary cores.
K=8;ell=73;root=8;D=7
assert ell>D*D+2*D+4 and pow(root,3,ell)==1 and root!=1
h=lcm(3,K)
P=progression(-1,h*ell,50,1)[0]
r=next(x for x in range(h*ell) if x%h==h-1 and x%ell==root)
tail=progression(r,h*ell,P+2,6)
blocks=[(P,P+1)]+[(p*p,S(p,2)) for p in tail]
N=prod(x for x,_ in blocks);sig=prod(y for _,y in blocks)
assert gcd(N,sig)==1 and (sig-2*N-2)%(K*ell)==0
count=0
for m in range(1,len(blocks)):
    for row in combinations(range(len(blocks)),m):
        U=prod(blocks[i][0] for i in row)
        V=prod(blocks[i][1] for i in row)
        d=2*U-V
        if any(row):
            assert V%ell==0
            sign=-1 if 0 in row else 1
            assert d%ell==(2*sign*pow(root,2*(len(row)-int(0 in row)),ell))%ell
        assert d>D  # This finite product is only a literal residue control.
        count+=1
print(cnt,'fixed progression, exact sigma, congruence and gcd controls.')
print(count,'nontrivial proper unitary residues verified in the optional cubic variant.')
