"""C2-B checkpoint 21: proper-row chain for 906465 extensions (exact integer checks)."""
from math import gcd, isqrt, prod, log
from fractions import Fraction as Fr
def divs(m):
    sm=[d for d in range(1,isqrt(m)+1) if m%d==0]
    return sorted(set(sm+[m//d for d in sm]))
def sums(vals):
    a=1
    for v in vals:a|=a<<v
    return a
Y=906465;dY=divs(Y);S=sum(dY);s=S-Y;D=2*Y-S
assert (S,s,D)==(1693440,786975,119490) and gcd(2*Y,S)==210
A=sums(dY[:-1]);hol=((1<<(s+1))-1)^A
assert A&3==3 and not hol&(hol>>1)          # 0,1 in A; no two consecutive holes
H=[h for h in range(s//2+1) if hol>>h&1];F=max(H)+1;L=s-2*F+1
assert H==[2,14,17,70,73,85,88,91] and F==92 and L==786792
assert [h for h in range(s+1) if hol>>h&1]==H+[s-h for h in reversed(H)]
print('core: S s D =',S,s,D,' gcd(2Y,S)=210  H=',H,' F=',F,' L=',L)
print('chain bound for the first prime: p1 <=',(s-2*F+1)//2)
# direct full-bitset checks of the decomposition and of the excess window
for B in (17,19,17*17,17*19):
    dB=divs(B);N=Y*B;sB=sum(dB)
    PN=sums([d for d in divs(N) if d<N])
    AB=sums([d*e for e in dB for d in dY[:-1]])
    pb=sums(dB[:-1]);out=0
    for b in range(pb.bit_length()):
        if pb>>b&1:out|=AB<<(Y*b)
    assert out==PN
    T=s*sB;center=((1<<(T-2*F+1))-1)<<F
    assert AB&center==center
    E=S*sB-2*N
    if E>0:
        assert E==s*sB-Y*(2*B-sB) and AB>>E&1 and PN>>E&1
    print('B=%d: P(N)=Y*P(B)+A_B exact; A_B center full; E=%d %s'%(B,E,'in A_B' if E>0 else '(deficient)'))
# forced count after a genuine large jump: 96 S^2 t^2 < (210 S t-22050)(s t-184) for t>=12
a2=S*(210*s-96*S);a1=-(210*184*S+22050*s);a0=22050*184
assert a2>0 and all(a2*t*t+a1*t+a0>0 for t in range(12,10**4)) and 2*a2*12+a1>0
print('j>=1: abundance after a chain failure needs r>=49 more primes; limit 105 s/S =',float(Fr(105*s,S)))
x=Fr(D,S);Qm1=(s-2*F+1)//2   # j=0: first prime p1 > 393396, Q-1 >= 393396
lb=Qm1*(x-x*x/2)
print('j=0: needs r >',float(lb),'-> r >=',int(lb)+1)
