"""Independently enumerate boundary coins, query strips and two exact carry controls."""
from math import isqrt


for M,P,D0,T0,B0,C0,e0 in [(315,97,6,48,2,0,1),(41265,509,162,72,2,0,2)]:
    assert M%P and all(P%d for d in range(2,isqrt(P)+1))
    ds = [d for d in range(1,M) if M%d==0]
    s = g = 0
    A = 1
    for d in ds:
        g = max(g,d-s)
        s += d
        A |= A<<d
    S = M+s
    D = M-s
    T = 2*M-D*P
    assert P>=2*D and 0<T<P and g==2
    B = s+1-A.bit_count()
    C = 0
    for v in range(1,D):
        if v==(D+1)//2:
            continue
        lo, hi = P*v-D+1, P*v
        if hi>s:
            assert lo>=M
            lo,hi = S-hi,S-lo
        assert 0<=lo<=hi<=s
        C += sum(1-(A>>w & 1) for w in range(lo,hi+1))
    assert (D,T,B,C)==(D0,T0,B0,C0)
    R = {0}
    Y = A|(A<<M)
    for exponent in range(1,4):
        V={v for v in range(D+1) if any(P*v>=u and Y>>(P*v-u)&1 for u in R)}
        if D in V:
            assert exponent==e0
            print(M,P,'D,T,B,C:',D,T,B,C,'first semiperfect exponent:',exponent)
            break
        assert len(R)*(D-len(V)-1)<=C
        R=V
    else:
        raise AssertionError('control did not accept')
