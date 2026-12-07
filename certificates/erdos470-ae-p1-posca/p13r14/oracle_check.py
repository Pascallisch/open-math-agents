"""Cross-check of the r-arm against the director/Terra division oracle (terra-p13-arm-audit.md, eq. (1)):
P=Tn+u, solution iff 0<u<T, t=n+1, u t^3 = P+157 n.  Our r-arm (C and p13arms.Eq.r_arm) starts at max(floor(P/T), y),
walks to the largest t with f(t)<=0 and tests f(t)==0.  Here: for both seeds, at split boundaries and 200000 random r
per seed, check (a) the real crossing lies in (n, n+2), so the walk from max(n, y) reaches floor(t*) in <= 2 steps, (b) both tests agree (all None)."""
import random, gmpy2
from gmpy2 import mpz
import gap6_split_director as G
from p13arms import Eq
random.seed(14)
for name, H, S, _ in G.seeds:
    A, B = 104*S, 105*H; k = (43, 20) if name == 'trap' else (5, 2); E = Eq(A, B, 157, k)
    rs = [int(E.rlo), int(E.rlo)+1, int(E.c)-2, int(E.c)-1] + [random.randrange(int(E.rlo), int(E.c)) for _ in range(200000)]
    agree = 0; landed = 0
    for r in rs:
        r = mpz(r); P = A*(r+1)*(r+7); T = B*r*(r+6) - P; n, u = divmod(P, T)
        orac = (0 < u and u*(n+1)**3 == P + 157*n and n+1 >= E.y)
        mine = E.r_arm(r) is not None
        agree += (orac == mine)
        f = lambda t: T*t**3 - P*(t*t+t+1) + 157
        landed += f(n) < 0 < f(n+2)   # unique real crossing t* in (P/T, P/T+1) subset (n, n+2)
    print(f"{name}: r tested {len(rs)} (incl. r_lo, r_lo+1, c-2, c-1), oracle==r_arm {agree}, crossing in (n,n+2) {landed}")
