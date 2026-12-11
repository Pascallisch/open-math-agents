"""POSCA-07: inherited structural inputs (iff 86acbbf9 and its sources) and Dot item 1."""
from math import gcd
from nt import sigma, factor, divisors
ok=True
def chk(label, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ")+label)

print("== inherited: 3*5*7 | m, one of 9,11,13 | m ==")
def subset_sums(xs):
    s={0}
    for x in xs: s|={y+x for y in s}
    return s
chk("3 not in subset sums of {1}", 3 not in subset_sums([1]))
chk("5 not in subset sums of {1,3}", 5 not in subset_sums([1,3]))
chk("7 not in subset sums of {1,3,5}", 7 not in subset_sums([1,3,5]))
chk("14 not in subset sums of {1,3,5,7}", 14 not in subset_sums([1,3,5,7]))
print("  (so, since 3,5,7 and 14 are in [0,T] and not holes for T>=14, each must be a proper divisor or sum of them;")
print("   proper divisors other than 1 below x must be >= x to help, so 3,5,7 | m and one of 9,11,13 | m.)")

print("\n== inherited: m not square, S even ==")
chk("sigma(11025) = 22971 > 22050 = 2*11025", sigma(11025)==22971 and 22971>22050)

print("\n== inherited: 5 || m ==")
for n,exp in [(1575,3224),(5775,11904),(6825,13888)]:
    chk(f"sigma({n})={sigma(n)} (claimed {exp}), > 2n={2*n}: abundant", sigma(n)==exp and sigma(n)>2*n)
print("  1575=3^2*5^2*7, 5775=3*5^2*7*11, 6825=3*5^2*7*13; if 25|m and 105|m then one of these divides m.")

print("\n== inherited: T>=87, D<=6T/29, 6|S, 6|D, 6|E ==")
chk("sigma(105)=192, T(105)=87", sigma(105)==192)
from fractions import Fraction
chk("64/35 - 1 = 29/35 so T/m >= 29/35, m <= 35T/29, D = m-T <= 6T/29", Fraction(64,35)-1==Fraction(29,35) and Fraction(35,29)-1==Fraction(6,29))

print("\n== Dot item 1: 7 || m ==")
for n,exp in [(2205,4446),(8085,16416),(9555,19152)]:
    chk(f"sigma({n})={sigma(n)} (claimed {exp}), > 2n={2*n}: abundant; factors {factor(n)}", sigma(n)==exp and sigma(n)>2*n)
print("  2205=3^2*5*7^2, 8085=3*5*7^2*11, 9555=3*5*7^2*13; if 49|m, 5||m, 105|m, one of 9,11,13|m => one divides m.")

print("\n== Dot item 1: 48 | S and D = 6 mod 12 ==")
# symbolic check over residue classes: m = 35*u with gcd(u,35)=1, u odd, 3|u; S = 48*sigma(u)
# check 2m = 6 mod 12 for odd m divisible by 3
chk("for all odd m<100000 divisible by 3: 2m = 6 mod 12", all((2*m)%12==6 for m in range(3,100000,2) if m%3==0))
chk("odd residues mod 12 divisible by 3 are exactly {3,9}", sorted({r for r in range(12) if r%2==1 and r%3==0})==[3,9])

print("\n== Dot item 1: D=6 central multiples of six ==")
# T<E<m, 6|E, D=6: T = m-6; m = 3 mod 6 (odd, 3|m)
bad=[]
for m in range(9,200000,6):
    if m%2==0: continue
    T=m-6
    c=[E for E in range(T+1,m) if E%6==0]
    if c!=[m-3]: bad.append(m)
chk("odd m = 3 mod 6: the only multiple of 6 in (m-6, m) is m-3", not bad)
chk("D=6: S/2 = (2m-6)/2 = m-3", all((2*m-6)//2==m-3 for m in range(9,1000,6)))
print("\nALL PASS" if ok else "\nSOME FAIL")
