"""POSCA-07 item 2: recompute Dot's pairing inequality and cubic identity exactly."""
from fractions import Fraction
from poly import *
print("== pairing inequality (a+1)(a+5)/(a(a+4)) < (a+3)/(a+1), a>5 ==")
# cleared: a(a+3)(a+4) - (a+1)^2 (a+5)
lhs=prod([[0,1],[3,1],[4,1]]); rhs=mul(mul([1,1],[1,1]),[5,1])
d=sub(lhs,rhs); print("a(a+3)(a+4) - (a+1)^2(a+5) =", fmt(d))
# in variable a: claimed a-5
print("equals a-5:", d==[-5,1])

offs=[4,8,10,14,16,20,22,26,28]
print("\n== ordered lower bounds ==")
print("offsets", offs)
# numerator product of paired bound: prod (T+o)/(T+o-1)
num=prod([lin(o) for o in offs]); den=prod([lin(o-1) for o in offs])
# after pairing: prod over a=T+3,9,15,21 of (a+3)/(a+1) times (T+28)/(T+27)
pnum=prod([lin(6),lin(12),lin(18),lin(24),lin(28)])
pden=prod([lin(4),lin(10),lin(16),lin(22),lin(27)])
# check pairing identity symbolically: (a+1)(a+5) * (a+1)  vs ... just verify ratio inequality by cross mult for each pair
for a0 in [3,9,15,21]:
    L=mul(lin(a0+1),lin(a0+5)); R1=mul(lin(a0),lin(a0+4))   # pair product = L/R1
    # target (a+3)/(a+1): check L*(a+1) < R1*(a+3) i.e. R1(a+3)-L(a+1) >0
    diff=sub(mul(R1,lin(a0+3)), mul(L,lin(a0+1)))
    print(f"a=T+{a0}: denominator*target_num - numerator*target_den =", fmt(diff), "; positive for T>=0:", all(c>=0 for c in diff) or ev(diff,0)>0)

print("\n== compare paired product P2 with (T+18)/(T+9) ==")
# P2 < (T+18)/(T+9)  <=>  pden*(T+18) - pnum*(T+9) > 0
D=sub(mul(pden,lin(18)), mul(pnum,lin(9)))
print("pden*(T+18) - pnum*(T+9) =", fmt(D))
# Dot: after cancelling T+18: (T+4)(T+10)(T+16)(T+22)(T+27) - (T+9)(T+6)(T+12)(T+24)(T+28)
Dc=sub(prod([lin(4),lin(10),lin(16),lin(22),lin(27)]), prod([lin(9),lin(6),lin(12),lin(24),lin(28)]))
print("Dot's cancelled difference           =", fmt(Dc))
print("D == (T+18)*Dc :", D==mul(lin(18),Dc))
print("Dot's cubic 18T^3+436T^2-2768T-55296 :", fmt(Dc)==fmt([-55296,-2768,436,18]))
print("Dc(87) =", ev(Dc,87), "; Dc increasing for T>=87:", "derivative 54T^2+872T-2768 >0 at 87:", 54*87**2+872*87-2768)
# T substitution: T=6k+3
print("\n== full nine-factor bound, no pairing ==")
# prod offs (T+o)/(T+o-1) < (T+18)/(T+9) <=> den*(T+18) - num*(T+9) >0
F=sub(mul(den,lin(18)), mul(num,lin(9)))
print("degree", len(F)-1, ":", fmt(F))
for T in range(3,400,6):
    if ev(F,T)<=0: print("first T=3 mod 6 with full product >= bound:", T, "value", ev(F,T)); break
# find exactly where the full product inequality holds
bad=[T for T in range(3,2000,6) if ev(F,T)<=0]
print("T=3 mod 6, T<2000 where nine-factor product is NOT < (T+18)/(T+9):", bad[:5], "...", bad[-3:] if bad else "", "count", len(bad))
# nine-factor product vs paired product
print("\npaired product minus nine-factor product sign at T=87:", )
from math import gcd
P9=Fraction(ev(num,87),ev(den,87)); P2=Fraction(ev(pnum,87),ev(pden,87)); B=Fraction(87+18,87+9)
print(" nine-factor =", P9, "\n paired      =", P2, "\n bound       =", B)
print(" nine<bound:", P9<B, " paired<bound:", P2<B, " nine<paired:", P9<P2)
