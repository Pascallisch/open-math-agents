"""Bounded exact audit of the published sparse control's deficient prefix."""
from math import prod

blocks = [(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),
          (1033,1),(1051,1),(1087,1),(1951,1),(68311,1),
          (173592403,1),(88494327859513,1)]
H = prod(p**a for p,a in blocks)
A = prod((p**(a+1)-1)//(p-1) for p,a in blocks)
s, d, F = A-H, 2*H-A, 954
assert d>=2 and H>=64*F*F and s>=2*F
coins=[1]
for p,a in blocks:
    coins=[v*p**j for v in coins for j in range(a+1)]
coins=sorted(x for x in coins if x<H)
assert len(coins)==61439 and len(set(coins))==len(coins) and sum(coins)==s
first=coins[:20]
assert first==[1,3,5,7,9,15,21,35,45,63,105,315,317,951,967,991,997,1033,1051,1087]
total=sum(first)
bits=1
for x in first:
    bits |= bits<<x
assert total==8018
mask=((1<<(total-2*F+1))-1)<<F
assert bits&mask==mask
smallest_slack=None
for x in coins[20:]:
    slack=total-2*F+1-x
    assert slack>=0
    smallest_slack=slack if smallest_slack is None else min(smallest_slack,slack)
    total+=x
assert total==s and smallest_slack==4526
low=(A-F)//d+1
high=(2*H-1)//d
assert low==high==100088415977033525 and low%25==0
bad=[]
for p,a in blocks:
    Sp=(p**(a+1)-1)//(p-1)
    E=A//Sp-p*d
    if not (F<=E<=s-F):
        bad.append((p,E))
assert len(bad)==1 and bad[0][0]==88494327859513 and bad[0][1]<0
p=bad[0][0]
assert d*p*p>2*H
print('PASS', 'proper_divisors',len(coins),'fold_slack',smallest_slack,
      'unique_window_integer',low,'existing_exception',p,'saturation_deficient',True)

# Remove the only noncrossing existing block; certify all its powers symbolically.
from fractions import Fraction
x=88494327859513
V=H//x
SV=A//(x+1)
sV=SV-V
D=2*V*(x-1)-SV*x
assert D>0 and x*F<=sV-2*F+1 and (x+1)*sV>=V+2*F-1
vcoins=[1]
for p,a in blocks:
    if p==x: continue
    vcoins=[v*p**j for v in vcoins for j in range(a+1)]
vcoins=sorted(v for v in vcoins if v<V)
assert len(vcoins)==30719 and vcoins[:20]==first
vsum=sum(vcoins[:20])
for coin in vcoins[20:]:
    assert coin<=vsum-2*F+1
    vsum+=coin
assert vsum==sV
T1=Fraction(2*V*(x-1)*x,D*x+SV)
T2=Fraction(2*V*(x-1)*x*x,D*x*x+SV)
Tinf=Fraction(2*V*(x-1),D)
def floorfr(t):
    n=t.numerator//t.denominator
    return n,t-n
n1,f1=floorfr(T1)
n2,f2=floorfr(T2)
ni,fi=floorfr(Tinf)
assert n1==100088415977033525 and n1%25==0
assert n2==ni==100088415978312720 and n2%2==0
assert all(Fraction(1,2)<f<Fraction(3,5) for f in (f1,f2,fi))
d1=(D*x+SV)//(x-1)
assert (D*x+SV)%(x-1)==0 and d1>2*F
print('TOWER PASS','first_floor',n1,'later_floor',n2,'D_positive',True,
      'V_center_fold',True,'all_d_gt_2F',True)
