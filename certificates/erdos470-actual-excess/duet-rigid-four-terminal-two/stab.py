"""Digest of the zero-ratio data for one vector, to test whether it depends only on capped heights."""
import sys, hashlib, sympy as sp
from runge3j import analyse
from zeroB import kappas
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2].split('.'))
r, (a, b, c), q = analyse(off, hts)
k2, k1, k0, ser = kappas(r, b, c)
dig = lambda e: hashlib.sha1(str(sp.factor(e)).encode()).hexdigest()[:10]
print("m", r['m'], "d", r['d'], "k0", k0, "k1", k1, "k2", k2, "a", dig(a), "b", dig(b), "c", dig(c), "A3", dig(r['A3']))
