"""Exact check of the proper-row decomposition P(YB) = Y*P(B) + A_B, A_B = sum_{e|B} e*P(Y),
for coprime odd Y, B (computed independently by brute-force bitsets)."""
from math import gcd, isqrt
def divs(m):
    sm=[d for d in range(1,isqrt(m)+1) if m%d==0]
    return sorted(set(sm+[m//d for d in sm]))
def sums(vals):
    a=1
    for v in vals:a|=a<<v
    return a
cases=0
for Y in range(15,400,2):
    dY=divs(Y);PY=sums(dY[:-1])
    for B in (11,13,17,19,23,121,143,169,187,209,221,247,289,323,1001,2431):
        if gcd(Y,B)>1:continue
        dB=divs(B);N=Y*B
        PN=sums([d for d in divs(N) if d<N])
        AB=sums([d*e for e in dB for d in dY[:-1]])
        pb=sums(dB[:-1]);out=0
        for b in range(pb.bit_length()):
            if pb>>b&1:out|=AB<<(Y*b)
        assert out==PN,(Y,B)
        cases+=1
print('proper-row decomposition exact on',cases,'coprime pairs')
