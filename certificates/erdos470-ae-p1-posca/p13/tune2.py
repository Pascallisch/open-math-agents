import p13reduce as R
import gap6_split_director as G
from fractions import Fraction as F
def strong(arm, lo, hi, cap=1000000):
    groups = []
    for p, m in R.PP:
        cl = R.proj[m][arm]
        if G.safe_add(groups, m, cl, cap): groups.append((m, cl))
    return G.count_interval(groups, lo, hi)[0]
print("strong-filter slots inside the light-run coverage: r-arm", strong(0, R.r_lo, 691802610899399), " t-arm", strong(1, R.y3, 346343068070999))
for k in (F(21,10), F(43,20), F(11,5), F(9,4)):
    c = -(-(k.numerator*R.A) // (k.denominator*R.d)); u = R.u_of(c)
    nr = strong(0, R.r_lo, c-1); nt = strong(1, R.y3, u)
    print(f"k={k} c={c} u={u}: r slots {nr}  t slots {nt}  python cost {nr*8.48e-6 + nt*1.38e-6:.0f} s", flush=True)
