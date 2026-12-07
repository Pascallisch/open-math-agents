"""Planted controls: pretend target T'=I(M7) for an admissible 7-block M7; census+proc must find it (c'=0)."""
import subprocess, mpmath, sys
from math import gcd, prod
sig = lambda p, e: (p**(e+1)-1)//(p-1)
mpmath.mp.dps = 40
FORB = 3*5*7*317
plants = [[(947,4),(953,2),(967,1),(983,2),(1093,1),(1237,1),(1889,2)],     # all finite heights
          [(947,6),(953,8),(967,1),(991,1),(997,1),(1033,1),(2203,1)],     # tail heights (needs splitting)
          [(947,4),(953,16),(991,1),(997,1),(1087,1),(1093,1),(1447,1)]]
ok = 0
for i, M7 in enumerate(plants):
    for p, e in M7: assert gcd(sig(p, e), FORB) == 1, (p, e)
    M = prod(p**e for p, e in M7); S = prod(sig(p, e) for p, e in M7)
    lt = mpmath.log(mpmath.mpf(S)/M)
    r = subprocess.run(["./census7", mpmath.nstr(lt, 25), f"ctl{i}.txt"], capture_output=True, text=True).stdout.strip()
    g = gcd(S, M); Bp, Cp = M//g, S//g          # Bp*sigma(M7) - Cp*M7 = 0
    o = subprocess.run([sys.executable, "proc.py", f"ctl{i}.txt", str(Bp), str(Cp)], capture_output=True, text=True).stdout
    found = "WITNESS" in o and str(sorted(M7))[1:-1].replace("), (", "") is not None and all(f"({p}, {e}, False)" in o for p, e in M7)
    print(f"plant {i}: {M7}\n  census: {r}\n  proc: {o.strip()[:600]}\n  found planted: {found}")
    assert found; ok += 1
print("planted controls passed:", ok)
