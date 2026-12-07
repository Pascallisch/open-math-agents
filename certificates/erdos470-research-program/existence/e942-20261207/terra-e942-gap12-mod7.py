from math import gcd,isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
assert 104*S%7==2 and gcd(H,S)==gcd(S,105*157)==1
S3=S
for p in (10000000000000079,100000000000000019,1000000000000000079):S3*=p*p+p+1
assert 104*S3%7==2
for h in range(7):
    vals=set()
    for t in range(1,7):
        st=(t*t+t+1)%7
        for r in range(1,7):
            s=(r+h)%7
            if not s or not st or (r+1)%7==0 or (s+1)%7==0:continue
            vals.add(st*(r+1)*(s+1)%7)
    print(f'gap_mod7={h} output_products={sorted(vals)}')
    if h in (2,5):assert 5 not in vals
# Any listed height has the same or a smaller nonzero output palette modulo 7.
height_classes=(0,2,6,12,14,20,26,30)
for e in height_classes:
    vals={sum(pow(t,j,7) for j in range(e+1))%7 for t in range(1,7)}-{0}
    assert vals <= {1,3,6}
print('even_height_classes_mod42',height_classes,'nonzero_outputs_subset=[1,3,6]')
# A physically factored local countercontrol at a different gap.
t,r,s=1049,1291,1297
assert all(prime(p) for p in (t,r,s)) and len({t,r,s})==3
Q=H*t*t*r*s; sig=S*(t*t+t+1)*(r+1)*(s+1)
assert gcd(Q,sig)==gcd(sig,105*157)==1
F=104*sig-105*Q-157;E=942+6*F
assert F>0 and F%7==0
print(f'gap6_control t={t} r={r} s={s} Q={Q} sigma={sig} F={F} E={E} gcds=1,1')
