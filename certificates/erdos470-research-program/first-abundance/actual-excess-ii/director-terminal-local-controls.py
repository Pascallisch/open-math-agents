from math import gcd, isqrt

def sigma(n): return sum(d for d in range(1,n+1) if n%d==0)
M=19215;b=sigma(M);delta=b-2*M
assert (b,delta,sigma(M//5))==(38688,258,6448)
assert sigma(M//5)<2*(M//5) and gcd(M,b)==3
assert gcd(43*41,149)==1
for q in (0,1,2,3,11,103):
 assert delta*q*q+b*q+b-2034==6*(43*q+41)*(q+149)
M=15371;b=sigma(M);delta=b-2*M
assert (b,delta,gcd(M,b))==(16200,-14542,1)
assert gcd(11*7,661*1157)==1
assert 7*b<8*M
for q in (0,1,2,3,11,103):
 assert delta*q*q+b*q+b-2==-2*(11*q+7)*(661*q-1157)
# Literal unit-root test modulo M: the old checker did not test the enlarged input.
q=167683
assert q>b and all(q%r for r in range(2,isqrt(q)+1))
sq=q*q+q+1
assert (delta*q*q+b*q+b-2)%M==0
assert sq%M==890 and sq%19==16 and sq%M!=1
assert b*sq%M==2 and gcd(sq,M)==1
N=M*q*q; sigmaN=b*sq
assert gcd(N,sigmaN)==1 and sigmaN<2*N and (sigmaN-2*N)%M==2
print('Both factorizations and core checks passed; explicit prime q',q)
print('sigma(q²) mod M',sq%M,'mod 19',sq%19,'product mod M',b*sq%M)
print('Enlarged N is deficient, globally coprime, and excess ≡ 2 mod M.')
