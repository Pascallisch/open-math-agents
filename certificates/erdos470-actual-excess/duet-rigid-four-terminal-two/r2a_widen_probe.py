"""Probe (sizing only): R2a error Ej(P) below P_band, i.e. the widened j-range [Jlo - Ej, Jhi + Ej] at smaller P."""
import sys, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.getcwd())
sys.argv = ['r2a.py'] + sys.argv[1:3]
src = open('r2a.py').read().split("Pb = None")[0]
exec(src)
for k in range(8, 65):
    Pv = Fr(math.ceil(10**(k/8.0))); E_ = errs(Pv)
    if E_ is not None:
        print("P = %.3g : Ej = %.4g  -> j in [%d, %d]" % (float(Pv), float(E_), math.ceil(Jlo - E_), math.floor(Jhi + E_)))
