"""Exact checks of the small corners in the analytic interval proof."""
from fractions import Fraction as F
from itertools import product
def sig(q,a):
    return (q**(a+1)-1)//(q-1) if a>=0 else 0
def power(q,P):
    T=q
    while T<P:T*=q
    return T
def prev_adjust(q,T):
    M=T//q
    if M==1:return 0
    return M-F(M-q,q-1)

assert F(8*(11-4),27*11)>F(2,11)
assert F(17,91)>F(1,6)
assert F(1,7)>F(5,39)
for P in (9,27):
    T=49
    assert F(T-1,7*P)+F(T-7,6*P)>F(2,7)
assert F(13,42)-F(55,42*81)>F(2,7)
for P in (11,13,17,19,23,29,31,37,41,43,49):
    T=power(3,P)
    assert F(1,3)+F(3*T-5,14*P)>prev_adjust(3,T)/P
    assert F(1,3)+F(5*T-13,7*P)>1
assert F(1,3)+F(11,42)+F(3,7)>1

# Literal adjacent length tests on arithmetic bounds at several hundred heights.
# f bounds s/H, beta bounds s(A)/A; all are lower values for a genuinely abundant input.
counts={}
for p,q in ((3,5),(5,3),(3,7),(7,3),(3,11),(11,3),(3,13),(13,3)):
    for a in range(1,61):
        P=p**a; T=power(q,P); t=1; z=q
        while z<T:z*=q;t+=1
        assert z==T
        f=F(2*P*(q-1),q*sig(p,a))-1
        beta=F(q-2,q)
        # Width units are H. Upper bounds on the fringe term use 2g-1<=s.
        if {p,q}=={3,5}:
            L=(sig(p,a)+sig(q,t)-2+P*q)*f
        elif p==3 and q==7 and a==1:
            L=(sig(p,a)+sig(q,t)-2)*f
        else:
            pre=(sig(p,a)-1)*f
            for i in range(a):
                assert pre>=p**i
                pre+=p**i
            if q==3:L=beta*P+(sig(q,t)-2)*f
            else:L=beta*P+(T-1)*f
        if {p,q}=={3,5} or (p==3 and q==7 and a==1):
            for i in range(a):
                assert L>=p**i
                L+=p**i
        if q==3 or q==7 or {p,q}=={3,5}:
            for j in range(1,t):
                assert L>=q**j
                L+=q**j
        assert L>=P, (p,q,a,L,P)
        counts[p,q]=counts.get((p,q),0)+1
print('Checked the analytic edge margins and',sum(counts.values()),'exact arithmetic profiles:',counts)
