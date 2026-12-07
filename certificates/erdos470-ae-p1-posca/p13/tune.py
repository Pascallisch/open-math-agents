import p13reduce as R
from fractions import Fraction as F
for k in (F(9,4), F(5,2), F(11,4), F(3), F(7,2)):
    c = -(-(k.numerator*R.A) // (k.denominator*R.d))
    (rl, rh, nr, pr), (tl, th, nt, pt) = R.arm_counts(c, cap=1000000)
    print(f"k={k} c={c}: r-arm [{rl},{rh}] slots {nr} (period {pr}); t-arm [{tl},{th}] slots {nt} (period {pt}); total {nr+nt}", flush=True)
