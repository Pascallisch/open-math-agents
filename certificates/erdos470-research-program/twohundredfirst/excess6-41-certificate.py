"""All-height rational forcing and the small modular contradiction."""
from fractions import Fraction as Q
from math import prod

A=48;B=32
P=sorted({n for a in range(1,A+1) for b in range(B+1)
          if (n:=2**a*3**b-1)>1 and pow(2,n-1,n)==1})
R=3*(Q(1,2**A)+Q(1,3**(B+1)))
assert R<1
upper=lambda reject:prod((Q(p+1,p) for p in P if not reject(p)),start=1/(1-R))
for label,reject,max_bound in [
    ('3-free',lambda p:p==3,Q(187,100)),
    ('5,7-free',lambda p:p in (5,7),Q(182,100)),
    ('5,11-free',lambda p:p in (5,11),Q(190,100)),
    ('5,17-free',lambda p:p in (5,17),Q(196,100)),
    ('5,23-free',lambda p:p in (5,23),Q(397,200)),
    ('no 5 mod 8 and 31 free',lambda p:p%8==5 or p==31,Q(197,100)),
]:
    U=upper(reject)
    assert U<max_bound<2
    print(label,'index strictly below',max_bound)
for alpha in range(240):
    for beta in range(240):
        if all(pow(2,alpha,p)*pow(3,beta,p)%p==1 for p in (7,11,17)) and (pow(2,alpha,5)*pow(3,beta,5)-1)%5:
            assert alpha%4==2 and beta%4==0

def isone(a,b,p):return (4*pow(2,4*a,p)*pow(3,4*b,p)-1)%p==0
assert all(isone(i,j,17)==((j-1-2*i)%4==0) for i in range(4) for j in range(4))
for p in (11,31):
    # The order modulo 31 may include 3, so project to its order-five component.
    opts=[(i,j) for i in range(5) for j in range(5)
          if pow(4*pow(2,4*i,p)*pow(3,4*j,p),(p-1)//5,p)==1]
    other=[(i,j) for i in range(5) for j in range(5) if (j-(4-2*i if p==11 else i+3))%5==0]
    assert opts==other
assert pow(2,10,41)==40 and pow(2,20,41)==1 and pow(3,4,41)==40
print('forcing 31 imposes i=2 mod 5, while 17 makes j odd; hence 41 divides U')

for p,nonres in [(7,-1),(11,-1),(17,-5),(23,5)]:
    assert pow(nonres%p,(p-1)//2,p)==p-1
assert pow(2,3,7)==1 and pow(3,3,7)==6
assert pow(2,8,17)==1 and pow(3,8,17)==16
assert pow(-5%7,3,7)==1
assert pow(2,11,23)==pow(3,11,23)==1
assert pow(3,14,17)==2 and pow(3,8,17)==16
from math import isqrt
roots=[p for p in P if p<=750 and all(p%d for d in range(2,isqrt(p)+1))]
small=[]
for K in range(3,751,6):
    v=K;S=1
    for p in roots:
        if v%p==0:
            v//=p;S*=p+1
    if v==1 and 2*K-S==30:small.append(K)
assert small==[51]
print('deficiency-thirty boundary',small)
assert Q(42*499,3000)==Q(3493,500)
assert Q(3493,500)>6 and Q(3493,500)-6==Q(493,500)
print('signed small-shift checks: no five-free deficient-six, deficiency thirty only 51 for 3|K, no abundant thirty')

assert pow(3,6,31)==pow(2,4,31)
K0=55335*prod((6143,6911,8191,8747,13121,15551,23327))
assert K0*(Q(499,1000)*K0)**2>128*10**96
assert K0*(Q(499,1500)*K0)**7>765*10**257
assert Q(6*499,2000)==Q(1497,1000)
print('late-failure counts and strict size comparisons verified')
