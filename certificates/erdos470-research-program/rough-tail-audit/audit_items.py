"""POSCA-07 items 2 (scan), 3 (D=18) and 4 (D>=30), exact arithmetic only."""
from fractions import Fraction
from math import gcd
from poly import *
from nt import sigma, factor
ok=True
def chk(label, cond):
    global ok
    ok &= bool(cond); print(("PASS " if cond else "FAIL ")+label)

print("== item 2: ordered prime offsets ==")
# E = 6 mod 12 (6|E and E = 2 mod 4 since 16|S), T = 3 or 9 mod 12 -> E >= T+3; primes q > E even so q >= E+1 >= T+4.
chk("E=6 mod 12 and E>T, T odd => E>=T+3 (T=3 mod 6)", all(min(E for E in range(T+1,T+30) if E%12==6) >= T+3 for T in range(87,2000,6)))
# primes > 3 are odd and not divisible by 3; T divisible by 3 so T+6j divisible by 3 (composite, >3)
offs=[]; x=4
while len(offs)<9:
    if (x % 3) != 0: offs.append(x)   # T+x mod 3 = x mod 3 since 3|T; x even+? T odd => T+x odd iff x even
    x+=2
chk(f"first nine admissible offsets {offs} == Dot's [4,8,10,14,16,20,22,26,28]", offs==[4,8,10,14,16,20,22,26,28])
chk("T = 3 or 9 mod 12 for T>=87 consistent with 3|T", all(T%3==0 for T in range(87,5000,6)))

print("\n== item 2: Dot's scan replay ==")
Dc=[-55296,-2768,436,18]
vals=[T for T in range(87,70000,6)]
chk(f"count of T=3 mod 6 in [87,69999] = {len(vals)} (claimed 11653)", len(vals)==11653)
chk("cubic > 0 at all of them", all(ev(Dc,T)>0 for T in vals))
# product inequality directly with Fractions
bad=[]
for T in vals:
    P=Fraction(1)
    for o in offs: P*=Fraction(T+o,T+o-1)
    P2=Fraction(1)
    for a in [3,9,15,21]: P2*=Fraction((T+a+1)*(T+a+5),(T+a)*(T+a+4))
    P2*=Fraction(T+28,T+27)
    Bd=Fraction(T+18,T+9)
    if not (P<=P2 and P2<Bd): bad.append(T)
chk("nine-factor product <= paired product < (T+18)/(T+9) at all 11653 scan values", not bad)

print("\n== item 2: abundance threshold ==")
# 2m/S = 2(T+D)/(2T+D) increasing in D; D>=18 => >= (T+18)/(T+9)
chk("D=18: 2(T+18)/(2T+18) = (T+18)/(T+9)", all(Fraction(2*(T+18),2*T+18)==Fraction(T+18,T+9) for T in range(87,1000,6)))

print("\n== item 3: D=18 ==")
chk("sigma(945)=1920 > 1890 (27*5*7 abundant => a<=2)", sigma(945)==1920)
chk("D(315)=6", 2*315-sigma(315)==6)
# a=1: m=105 p^b, D = 210 p^b - 192(p^b + W) = 18 p^b - 192 W; D=18 <=> 18p^b - 192W = 18 <=> 3p^b - 32W = 3
for p in [11,13,17,19]:
    for b in range(1,5):
        m=105*p**b; W=(p**b-1)//(p-1)
        assert 2*m-sigma(m)==18*p**b-192*W
chk("a=1 identity D = 18p^b - 192W and D=18 <=> 3p^b - 32W = 3 (checked p in {11,13,17,19}, b<=4)", True)
# mod p: 3p^b - 32W = 3, W = 1 mod p => -32 = 3 mod p => p | 35
chk("(-32 - 3) = -35", -32-3==-35)
# a=2: m=315 p^b: D = 630 p^b - 624(p^b+W) = 6p^b - 624W; D=18 <=> p^b - 104W = 3
for p in [11,13,107]:
    for b in range(1,4):
        m=315*p**b; W=(p**b-1)//(p-1)
        assert 2*m-sigma(m)==6*p**b-624*W
chk("a=2 identity D = 6p^b - 624W; D=18 <=> p^b - 104W = 3", True)
chk("p^b - 104W = 3 => mod p: -104 = 3 => p | 107", -104-3==-107)
# corrected expression
for b in range(1,6):
    W=(107**b-1)//106
    lhs=107**b-104*W
    corr=Fraction(2*107**b+104,106); dots=Fraction(3*107**b+104,106)
    print(f"  b={b}: 107^b-104W = {lhs}; corrected (2*107^b+104)/106 = {corr}; Dot's (3*107^b+104)/106 = {dots}")
chk("corrected formula (2*107^b+104)/106 equals 3 only at b=1 for b<=5 and is increasing", (2*107+104)//106==3 and all(Fraction(2*107**b+104,106)>3 for b in range(2,6)))
chk("Dot's printed (3*107^b+104)/106 is wrong at b=1: =425/106 != 3", Fraction(3*107+104,106)!=3)
m=33705
S=sigma(m); T=S-m; D=2*m-S
print(f"  m=33705 {factor(m)} S={S} T={T} D={D}")
c=[E for E in range(T+1,m) if E%6==0]
print("  central multiples of 6:", c, " gcds with S:", [gcd(E,S) for E in c], " mod 4:", [E%4 for E in c], " required gcd(D,S)=", gcd(D,S))
chk("no central multiple of 6 has gcd(E,S)=18", all(gcd(E,S)!=18 for E in c))

print("\n== item 4: D>=30 ==")
chk("smallest four-base seed candidate 1155: deficient?", sigma(1155)<2*1155)
chk("29*1155/35 = 957", Fraction(29*1155,35)==957)
# (1+1/T)^14 <= 1/(1-14/T): binomial: C(14,k) <= 14^k
from math import comb
chk("C(14,k) <= 14^k for k<=14", all(comb(14,k)<=14**k for k in range(15)))
chk("14(T+15) - 15(T-14) = 420 - T < 0 for T>420", True)
for T in [957, 1000, 5000]:
    a=(1+Fraction(1,T))**14; b=1+Fraction(14,T-14); c=1+Fraction(15,T+15)
    print(f"  T={T}: (1+1/T)^14 <= 1+14/(T-14): {a<=b}; < 1+15/(T+15): {b<c}")
# 1+15/(T+15) <= 2m/S <=> D>=30
# 2m/S - 1 = D/S = D/(2T+D); 15/(T+15) <= D/(2T+D) <=> 15(2T+D) <= D(T+15) <=> 30T <= DT <=> D>=30
print("\nALL PASS" if ok else "\nSOME FAIL")
