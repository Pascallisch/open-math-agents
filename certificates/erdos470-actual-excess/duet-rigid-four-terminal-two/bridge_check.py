"""Exact bridge identity for C1-UNIFORM-TAIL-TRANSFER (E470-C1).  usage: bridge_check.py offsets caps heights
For a member (heights) of the class (caps): with rho(x) = x^8 (sigma - sigma_7), h = x^9/H,
   Fc(P, x, j; e8 = rho, e9 = 0, h) == (x^9/H) * F_member      (identity of rational functions)
and the Z data (A3, a, b, c, kappa2, kappa1, kappa0) of the member equal those of the class."""
import sys, sympy as sp
caps_s, hts_s = sys.argv[2], sys.argv[3]
sys.argv = sys.argv[:3]
src = open('model_cert_fast.py').read().split("def check_E")[0]
src = src.replace("xs = sum(sig.coeff(u, i)*x**(Mx - i) for i in range(8)) + e8*x**(Mx - 8)",
                  "xs = sum(sig.coeff(u, i)*x**(Mx - i) for i in range(8)) + e8*x**(Mx - 8) + e9*x**(Mx - 9)")
src = "\n".join(l for l in src.splitlines() if not l.startswith(('print("F: tail', 'dep = ', 'top = ')))
exec(src)
from dd_general import masks
import t2base
hts = tuple(int(c) for c in (hts_s.split(",") if "," in hts_s else hts_s))   # "7,1,12" for two-digit heights
assert all((hh == cp) if cp < 7 else (hh >= 7) for hh, cp in zip(hts, caps)), "not a member"
H = sp.prod([(x + c_)**a_ for c_, a_ in zip(off, hts)])
S = sp.prod([sum((x + c_)**(a_ - i) for i in range(a_ + 1)) for c_, a_ in zip(off, hts)])   # sigma = S/H
sigma = S/H
sigma7 = sum(sig.coeff(u, i)*x**(-i) for i in range(8))
rho = sp.cancel(x**8*(sigma - sigma7))
hval = sp.cancel(x**9/H)
# the member's F, written out as in t2/t2base.buildT2 (model_run.py patches t2base.buildT2 to the cap model here)
km = masks(off, hts)[0]; Wm = 3*(x - P) + 9 - km; Tm = L*Wm + 9*L*(L - 1) + j
Fm = sp.expand(18*((L - 1)*S*(Tm**2 + Tm*Wm + Wm**2) - L*H*Tm**2 - Wm**2*(L + (x - P)/6)))
lhs = sp.cancel(Fc.subs({e8: rho, e9: 0, h: hval}) - hval*Fm)
print("member", off, hts, "of class", caps, ": Fc(rho, 0, x^9/H) - (x^9/H) F_member =", lhs)
# the member's Z data, computed in ../t2 where nothing is patched
import subprocess
code = ("import sympy as sp; from runge3j import analyse; from zeroB import kappas\n"
        "r, (a, b, c), q = analyse(%r, %r); k2, k1, k0, _ = kappas(r, b, c)\n"
        "print(sp.srepr([r['A3'], a, b, c, k2, k1, k0, r['d'], r['m']]))" % (off, hts))
out = subprocess.run(['python3', '-c', code], cwd='../t2', capture_output=True, text=True, timeout=3000).stdout.strip().splitlines()[-1]
memb = sp.sympify(eval(out, sp.__dict__))
same = all(sp.expand(u1 - u2) == 0 for u1, u2 in zip(memb, [A3, aa, bb, cc, k2, k1, k0, d, m]))
print("Z data (A3, a, b, c, kappa2, kappa1, kappa0, d, m) equal to the class's:", same)
print("BRIDGE-OK" if lhs == 0 and same else "BRIDGE-FAIL")
