"""Director's independent arithmetic replay of Team Existence's rough E=42 filters."""
from math import isqrt, prod, gcd

P=[n for n in range(43,398,2) if all(n%d for d in range(2,isqrt(n)+1))]
ok=[q for q in P if q%3==1 and q%5!=4 and q%7!=6]
def cannot_hit(ps,saturation=False):
    top=prod(q if saturation else q+1 for q in ps)
    bot=prod(q-1 if saturation else q for q in ps)
    return 13*top<15*bot
lo=ok[:8]
others=[q for q in P if q not in lo][:2]
assert max(others)<ok[8]
assert cannot_hit(lo+others,True)
assert cannot_hit(ok[:18])
assert 157 in ok[:20] and 313 in ok[:20] and (313+1)%157==0
assert all(cannot_hit([q for q in ok if q!=bad][:20]) for bad in (157,313))
print('Independent integer inequalities: at most 7 odd blocks at rank 10, squarefree rank at least 22')
def v2(n): return (n&-n).bit_length()-1
assert all(v2(15*q+7)==v2(q+1) for q in (1,3,5))
assert (-7*pow(15,-1,8))%8==7
roots={}
for sigma in range(1,7):
    for U in range(1,7):
        possible=tuple(q for q in range(1,7) if (13*sigma*(1+q+q*q)-15*U*q*q-7)%7==0)
        roots[U*pow(sigma,-1,7)%7]=possible
assert roots=={1:(5,),2:(),3:(),4:(1,3),5:(),6:(6,)}
n=45*43*61*prod(q**2 for q in [59,71,83,89,101,113,131])
v=n//45
total=prod(sum(q**j for j in range(e+1)) for q,e in ((3,2),(5,1),(43,1),(61,1),*((q,2) for q in (59,71,83,89,101,113,131))))
sv=total//78
assert gcd(v,sv)==gcd(105,sv)==1 and sv%3==1
assert v%7==5 and sv%7==6 and 2*n-total==11321893379662561438665737212758
print('Independent 2-adic and mod-7 controls and actual deficient nine-base prefix: passed')
