"""Independent low-band obstruction and the h=397 combined progression."""
from itertools import product
from math import prod
import sys
sys.set_int_max_str_digits(0)
from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_gcd, gf_pow_mod, gf_sub
B=9*313*17047**4*2159636974787**2
S=2*13*157*95467*84453435623223761*48854911779665276071
assert S==13*314*sum(17047**j for j in range(5))*sum(2159636974787**j for j in range(3))

def cofactor_residues(h,p):
    # Independent relaxation: ignore the joint group, only impose known
    # first-coordinate powers and whether the actual output can vanish.
    fresh=p>68 and B*S%p!=0
    U={B*pow(x,312,p)%p for x in range(1,p)}
    if fresh:U.add(0)
    out=set()
    for q in range(0 if fresh else 1,p):
        g=sum(pow(q,j,p) for j in range(313))%p
        u=(h*g+4*q)%p
        if u not in U or not (q or u):continue
        if not g:
            assert p==313 and q==1
            continue
        a=(2*h*pow(q,312,p)+8*(q-1))%p
        if bool(a)==bool(S%p):out.add(q)
    return out

assert all((13*sum(pow(q,j,32) for j in range(313))+4*q-B)%32==0 for q in range(1,32,2))
fail={13:7,45:3,77:17,109:5,141:3,173:13,205:37,237:3,269:5,333:3}
for h,p in fail.items():assert not cofactor_residues(h,p),(h,p)
print('Small modular failures:',fail,flush=True)

L1=84453435623223761; L2=48854911779665276071

def root_polynomial(h,l):
    f=[h]+[0]*310+[4,-4%l]
    r=gf_sub(gf_pow_mod([1,0],l,f,l,ZZ),[1,0],l,ZZ)
    return gf_gcd(f,r,l,ZZ)

assert root_polynomial(301,L1)==[1]
assert root_polynomial(365,L2)==[1]
assert list(range(13,397,32))==sorted([*fail,301,365])
print('Two independent large-output no-root checks; every marked quotient h is at least 397',flush=True)

h=397
R={2:[1]}
for p in (3,5,7,13,17,19,23,37,53,157,313):
    r=sorted(cofactor_residues(h,p)); assert r
    if len(r)==1:R[p]=r
for l in (L1,L2):
    g=root_polynomial(h,l); assert len(g)==2 and g[0]==1
    r=-g[1]%l; assert (h*pow(r,312,l)+4*r-4)%l==0
    R[l]=[r]
p=95467
R[p]=[q for q in range(1,p) if (h*pow(q,312,p)+4*q-4)%p==0]
assert R[p]
P=prod(R); weights=[P//m*pow(P//m,-1,m) for m in R]
least=min(sum(w*r for w,r in zip(weights,a))%P or P for a in product(*R.values()))
assert least>0
print('h=397 forced residue sets:',R)
print('CRT modulus',P,'least positive possible q',least)
print('q digits',len(str(least)),'q^312 digits',len(str(least**312)),'core digits lower bound',len(str(h*least**624)))
