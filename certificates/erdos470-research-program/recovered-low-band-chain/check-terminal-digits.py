"""Exact replay of weights and interval endpoints using synthetic sizes.

This is not a construction of a divisor-sum prefix or of a weird number.
"""
W=105*200001
F=W**2//200
M=W*(W**106+1)+W
s=M-210
T0=W-105
assert W%210==105
gap_multiples=[j for j in range(W-301,W+92,1) if j%210==0]
assert gap_multiples==[T0]
P=(2*M-T0)//210
assert 210*P==2*M-T0 and 105*P==M-T0//2
assert 92<=T0//2-210<T0//2<=W-302
assert 92<=T0-210<=W-302
def weight(ds,P):
    out=0
    for d in ds[::-1]: out=P*out+d
    return out
for a in range(1,16):
    ds=[T0-210]+[T0]*(a-1)
    rep=ds[:]
    for j in range(a%2,a,2):
        rep[j]+=105*P;rep[j+1]-=105
        assert W-210==rep[j+1]
        assert rep[j]-M in (T0//2-210,T0//2)
    assert weight(ds,P)==weight(rep,P)==T0*sum(P**j for j in range(a))-210
    for T in [s-F+1,M+210+2*F-1]:
        p=(2*M-T)//210
        assert p>3*F+419 and p<M//105
        hs=[T-210-p]+[T+1-p]*(a-1)+[1]
        assert all(F<=z<=s-F for z in hs[:-1])
        assert weight(hs,p)==T*sum(p**j for j in range(a))-210
print("Exact weights and digit bounds pass for both carries, a=1..15.")
