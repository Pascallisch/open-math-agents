"""Run a terminal-two script on the cap-K model 18 x^K G_K (sigma = S/H cut after s_K, 1/H dropped) instead of the
physical polynomial.  usage: model_run.py K script.py args...   (heights in args are the caps)"""
import sys, runpy, inspect, sympy as sp
K = int(sys.argv[1]); script = sys.argv[2]; sys.argv = [script] + sys.argv[3:]
import t2base, dd_general
from dd_general import P, x, j, L, masks
u_ = sp.Symbol('u_')
def build_model(offsets, heights):
    k, h, m = masks(offsets, heights)
    sig = sp.expand(sp.series(sp.prod(sum((u_/(1 + c*u_))**i for i in range(a + 1)) for c, a in zip(offsets, heights)), u_, 0, K + 1).removeO())
    xs = sum(sig.coeff(u_, i)*x**(K - i) for i in range(K + 1))          # x^K sigma_K
    D = x - P; W = 3*D + 9 - k; T = L*W + 9*L*(L - 1) + j
    F = sp.expand(18*((L - 1)*xs*(T**2 + T*W + W**2) - x**K*L*T**2))
    return k, h, m, F
t2base.buildT2 = build_model
import runge3
src = inspect.getsource(runge3.run).replace("assert n == sum(hts) - 2 and c3.LC() == 2*(m+81)", "assert c3.LC() == 2*(m+81), (c3.LC(), m)")
exec(src, runge3.__dict__)
if script.endswith('.py'):
    runpy.run_path(script, run_name='__main__')
else:      # a python expression using the patched modules
    print(eval(script))
