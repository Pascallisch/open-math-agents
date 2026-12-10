"""Widened R2a (E470-C1, proposed; R1_SIEVE_DESIGN section 3): exact j-range valid for all P >= P_lo, from the
same exact quantities as r2a.py (c1, c2, C0, C2, [Jlo, Jhi]) and its decreasing error Ej(P).
usage: r2a_widen.py offsets caps P_lo
Every band solution with P >= P_lo has integer j in [ceil(Jlo - Ej(P_lo)), floor(Jhi + Ej(P_lo))]: errs(P) is the
exact bound |j_b - J(v)| <= Ej(P) of r2a.py step 4, valid when its side conditions hold, and every term decreases in P.
Root selection: asserted exactly as max(|Jlo|, |Jhi|) + Ej(P_lo) < P_lo (P_lo - 3)."""
import sys, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.getcwd())
PLO = int(sys.argv[3])
sys.argv = ['r2a.py'] + sys.argv[1:3]
src = open('r2a.py').read().split("Pb = None")[0]
exec(src)
E_ = errs(Fr(PLO))
assert E_ is not None, "side conditions fail at P_lo"
jl, jh = math.ceil(Jlo - E_), math.floor(Jhi + E_)
Tsel = max(abs(Jlo), abs(Jhi)) + E_ < Fr(PLO)*(PLO - 3)
print("P_lo = %d ; Ej(P_lo) = %s (%.6g) ; root selection: %s ; integer j from %d to %d (%d values) ; %s" % (
    PLO, E_, float(E_), Tsel, jl, jh, jh - jl + 1, "PASS-R2A-WIDE" if Tsel else "FAIL-R2A-WIDE"))
