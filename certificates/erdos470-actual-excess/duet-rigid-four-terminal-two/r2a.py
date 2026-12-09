"""R2a (E470-C1, proposed): effective bound on j in the positive-ratio band, uniform in the members of a class.
usage: r2a.py offsets caps [T]
Band: delta_K <= v = Delta/P <= LMAX, with delta_K = 1778279/10^8 (band_narrow.py) and LMAX = 1805/10^4 >=
(sqrt(37) - 5)/6 (inherited R365 bound; (6*0.1805 + 5)^2 = 37.0029 > 37).  Model j-coefficients a0, a1, a2 of Fc(e),
|e| <= T (tails all have A <= -8).  Each a_k = M_k (l_k(v) + eta_k): l_k = the A = 0 part (a polynomial in v, tail-free),
eta_k = the A < 0 part, |eta_k| <= sum |c| T^tdeg LMAX^B u^A <= e_k(P) with u = Delta^2/P = v^2 P >= delta_K^2 P.
Root selection (section 8 (i)): j_b is the T > 0 root, which is the root of smaller modulus once P is large; and
j_b = -(a0/a1) f(rho), rho = a0 a2/a1^2, f(rho) = 2/(1 + sqrt(1 - 4 rho)), |f - 1| <= 2|rho| for |rho| <= 1/8.
Everything is enclosed with exact rational interval arithmetic on N subintervals of the band (v >= 0, so monomials
are monotone).  Output: c1 = min |l1|, c2 = min |l2|, C0 = max |l0|, C2 = max |l2|, the enclosure [Jlo, Jhi] of
J(v) = -l0/(v l1) on the band, P_band with e1 <= c1/2, e2 <= c2/2, 4|rho| <= 1/2 and |j_b - J(v)| <= 1/2 for P >= P_band;
so every solution in the band with P >= P_band has integer j in [ceil(Jlo - 1/2), floor(Jhi + 1/2)]."""
import sys, math
src = open('jr_const.py').read().split("Et = tdict(E)")[0]
exec(src)
from fractions import Fraction as Fr
DK = Fr(1778279, 10**8); LMAX = Fr(1805, 10**4)
assert (6*LMAX + 5)**2 > 37
NSUB = int(sys.argv[4]) if len(sys.argv) > 4 else 2000
def split(ak):
    t_ = tdict(sp.Poly(ak.as_expr(), P, dl, e8, e9, h), withz=False)
    base = [(k[0], k[1]) for k, co in t_.items() if k[2] == k[3] == k[4] == 0]
    M_ = max(base, key=lambda ab: ab[0] + Fr(3, 4)*ab[1])
    lv = {}; neg = {}; ok_ = True
    for (a, b, t8, t9, th, zk), co in t_.items():
        p_, q_ = a - M_[0], b - M_[1]; A = p_ + q_; B = -2*p_ - q_
        if A > 0 or B < 0: ok_ = False; continue
        if A == 0:
            if t8 or t9 or th: ok_ = False
            lv[B] = lv.get(B, 0) + co
        else:
            neg[A] = neg.get(A, 0) + abs(co)*T**(t8 + t9 + th)*LMAX**B     # |eta| <= sum_A neg[A] u^A
    return M_, lv, neg, ok_
def ienc(poly, lo, hi):   # exact enclosure of sum c v^B on [lo, hi], 0 <= lo
    L_ = sum(c_*(lo**B if c_ > 0 else hi**B) for B, c_ in poly.items()); U_ = sum(c_*(hi**B if c_ > 0 else lo**B) for B, c_ in poly.items())
    return L_, U_
(M0, l0, n0, ok0), (M1, l1, n1, ok1), (M2, l2, n2, ok2) = (split(ak) for ak in (a0, a1, a2))
okS = ok0 and ok1 and ok2 and (M0[0] - M1[0], M0[1] - M1[1]) == (1, -1) and (M0[0] + M2[0] - 2*M1[0], M0[1] + M2[1] - 2*M1[1]) == (-1, -1)
c1 = c2 = None; C0 = C2 = Fr(0); Jlo = Jhi = None
for i in range(NSUB):
    lo = DK + (LMAX - DK)*i/NSUB; hi = DK + (LMAX - DK)*(i + 1)/NSUB
    A0 = ienc(l0, lo, hi); A1 = ienc(l1, lo, hi); A2 = ienc(l2, lo, hi)
    if A1[0] <= 0 <= A1[1] or A2[0] <= 0 <= A2[1]: okS = False; break
    m1 = min(abs(A1[0]), abs(A1[1])); m2 = min(abs(A2[0]), abs(A2[1]))
    c1 = m1 if c1 is None else min(c1, m1); c2 = m2 if c2 is None else min(c2, m2)
    C0 = max(C0, abs(A0[0]), abs(A0[1])); C2 = max(C2, abs(A2[0]), abs(A2[1]))
    # J = -l0/(v l1): enclose v*l1 (sign fixed), then the quotient
    V1 = sorted([lo*A1[0], lo*A1[1], hi*A1[0], hi*A1[1]]); V1 = (V1[0], V1[-1])
    qs = [-x_/y_ for x_ in A0 for y_ in V1]
    Jlo = min(qs) if Jlo is None else min(Jlo, min(qs)); Jhi = max(qs) if Jhi is None else max(Jhi, max(qs))
print("class", off, caps, "m =", m, "; vertices", M0, M1, M2, "; shape/cone/tail-free:", okS, flush=True)
if not okS: print("FAIL-R2A"); sys.exit()
def eta(neg, Pv):  # bound on |eta| at P (u >= DK^2 P), decreasing in P
    u0 = DK*DK*Pv; return sum(cf_*u0**A for A, cf_ in neg.items())
def errs(Pv):
    e0, e1, e2 = eta(n0, Pv), eta(n1, Pv), eta(n2, Pv)
    if e1 > c1/2 or e2 > c2/2: return None
    r = (C0 + e0)*(C2 + e2)/((c1 - e1)**2)/(DK*Pv*Pv)      # |rho| <= M0 M2/M1^2 * ..., M0 M2/M1^2 = 1/(P Delta) <= 1/(DK P^2)
    if 4*r > Fr(1, 2): return None
    q = (e0 + C0*e1/c1)*2/c1                                  # |(l0+eta0)/(l1+eta1) - l0/l1|
    Ej = (q + 2*r*(C0 + e0)*2/c1)/DK                          # |j_b - J(v)|, using 1/v <= 1/DK
    return Ej
Pb = None
for k in range(4, 200):
    cand = Fr(math.ceil(10**(k/8.0)))
    E_ = errs(cand)
    if E_ is not None and E_ <= Fr(1, 2): Pb = cand; break
jl, jh = math.ceil(Jlo - Fr(1, 2)), math.floor(Jhi + Fr(1, 2))
# root selection (director 22:27Z): the smaller-modulus root must have T = j + L W + 9 L (L - 1) > 0. With W > 0 and
# L = P/3, L W + 9 L (L - 1) > P (P - 3), so |j| < P (P - 3) suffices; |j| <= max(|Jlo|, |Jhi|) + 1/2 on the band.
# P (P - 3) increases for P >= 2, so checking at P_band covers every P >= P_band.
Tsel = Pb is not None and max(abs(Jlo), abs(Jhi)) + Fr(1, 2) < Pb*(Pb - 3)
print("root selection: max(|Jlo|, |Jhi|) + 1/2 < P_band (P_band - 3): %s" % Tsel)
if not Tsel: Pb = None
print("c1 = %.6g ; c2 = %.6g ; C0 = %.6g ; C2 = %.6g ; J(v) on band from %.4f to %.4f ; P_band (log10) = %s ; integer j from %d to %d (%d values)" % (
    float(c1), float(c2), float(C0), float(C2), float(Jlo), float(Jhi), "%.2f" % math.log10(Pb) if Pb else None, jl, jh, jh - jl + 1))
print("PASS-R2A" if Pb else "FAIL-R2A")
