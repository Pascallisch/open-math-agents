"""Two exact abundant controls and a formal different-deficiency digit check."""
from sympy import divisor_sigma, divisors, factorint, isprime
from math import gcd
W=43785; S=int(divisor_sigma(W));assert 2*W-S==210
examples=((419,58237,630,1890,[973,417,315,63,45,35,21,9,7,5]),
          (421,35107,1050,3570,[1251,973,695,315,139,63,45,35,21,15,9,5,3,1]))
for p,q,d,E,certificate in examples:
 assert isprime(p) and isprime(q) and gcd(W,p*q)==1
 M=W*p;N=M*q; assert 2*M-int(divisor_sigma(M))==d
 assert int(divisor_sigma(N))-2*N==E and sum(certificate)==E
 assert len(set(certificate))==len(certificate) and all(N%x==0 and x<N for x in certificate)
 assert all(int(divisor_sigma(N//v))<2*(N//v) for v in factorint(N))
 print('strict abundant semiperfect control W,p,q,D(M),E:',W,p,q,d,E)
# Formal digit repair: actual D(M) is deliberately different, so this is not
# an actual target solution. It tests divisor rows and arithmetic only.
W=483945;U=151;h=5;M=W*U;T=W-105;P=(2*M-T)//(210*h)
assert 2*W-int(divisor_sigma(W))==210 and gcd(W,U)==1 and U>h
assert 2*M-210*h*P==T and isprime(P) and M%P
assert 2*M-int(divisor_sigma(M)) != 210*h
assert T%(2*h)==0 and M%h==0
s=int(divisor_sigma(W))-W
bits=1
for z in divisors(W):
 if z<W:bits|=bits<<int(z)
for d in (T,T-210*h):
 remainder=d-T//(2*h)
 assert 92<=remainder<=s-92 and (bits>>remainder)&1
 assert d+105*P==M//h+remainder
assert T-105==s
formalE=(T-210*h)+T*P
repaired=(M//h+(T-210*h)-T//(2*h))+(T-105)*P
assert formalE==repaired
print('formal carry W,U,h,P:',W,U,h,P,'actual D(M):',2*M-int(divisor_sigma(M)))
