from math import gcd,isqrt

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
    F=1
    for q in qs:
        assert trial(q) and (n-1)%q==0
        F*=q
    assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
    assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
A=104*S;B=105*H;r=359683477262617;t=1000000000000000079
pock(r,(2081,2440439));pock(t,(20658596041813,))
assert H%r and H%t and r!=t
C=A*(r+1);L=B*r*(t-1)-C*t;K=C*B*r+157*L
assert L>0 and K>0
print(f'physical_r={r} physical_t={t} L={L} K={K}')
prev=0
for a in range(1,6):
    st=sum(t**j for j in range(a+1));h=B*r*t**a-C*st
    assert (t-1)*h==L*t**a+C and h>prev and h>1
    prev=h
    g=gcd(h,K)
    if a<=4:assert g==1
    else:assert h>K
    if a in (2,4):
        Q=H*r*t**a;sig=S*(r+1)*st
        assert gcd(Q,sig)==gcd(sig,105*157)==1 and 105*Q>104*sig
    print(f'a={a} h={h} gcd_h_K={g} h_gt_K={h>K}')
print('L>0 and h increases; a<=4 cannot divide K, a>=5 exceeds K: no positive integer terminal s.')
# Positive algebraic control from the known exact gap-six planted equation.
t,r,s,a,A,B=5,11,17,2,967,1385
C=A*(r+1);L=B*r*(t-1)-C*t
st=sum(t**j for j in range(a+1));h=B*r*t**a-C*st;D=C*t-L*s;K=C*B*r+157*L
assert A*st*(r+1)*(s+1)-B*t**a*r*s==157
assert L>0 and h*D==K and (t-1)*h==L*t**a+C
assert ((t-1)*h-C)//L==t**a and (C*t-K//h)//L==s
print(f'planted A={A} B={B} t={t} r={r} s={s} h={h} D={D} identity=True')
