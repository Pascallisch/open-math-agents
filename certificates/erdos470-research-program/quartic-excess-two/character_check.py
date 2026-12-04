"""Independent mod-8 and mod-11 tests for the two cyclotomic divisors."""
from math import gcd, isqrt, prod

def geometric(z,n,m):
    return sum(pow(z,i,m) for i in range(n)) % m

def outputs(qmod):
    return [a for a in (1,3,5,7) if
            geometric(qmod,a,8) in (1,3) and geometric(-qmod,a,8) in (1,7)]

assert [outputs(q) for q in (1,3,5,7)] == [[1,3],[1],[1],[1,7]]
quadratic = {j*j % 11 for j in range(1,11)}
for t in range(2,10):
    assert [j for j in (1,3,7,9) if
            geometric(t,j,11) in quadratic and geometric(-t,j,11) in quadratic] == [1]
special = [n for n in range(3,90,2) if n%8 == 1 and n%11 in quadratic
           and all(n%p for p in range(2,isqrt(n)+1))]
assert special == [89]
for v in range(1,301):
    u=12*v
    t=u*u-5
    s=4*(72*v*v-8*v-1)
    assert (u-2)**2+2*t==3*s//2
    assert 2*(3*u-2)**2==9*s+44
    assert (u+2)*(3*u+6)*s==2*(u+1)*(3*u+5)*t+2
    if s%11==0:
        assert t%11==4
# Team Nonexistence's control shows large repeated output can coexist with semiperfection.
terms=[18802575,6267525,752103,264825,68373,3905,355,107,9,1]
h=3**2*5**2*11*71*107
p=90833
N=h*p*p
S=13*31*12*72*108*(p*p+p+1)
assert N==155133162495464175 and S-2*N==sum(terms)==26159778
assert len(set(terms))==len(terms) and all(N%z==0 and 0<z<N for z in terms)
print("Confirmed 4 base classes mod 8, 8 nonexceptional residues mod 11, first exceptional index 89, both norm identities, and semiperfect control.")
