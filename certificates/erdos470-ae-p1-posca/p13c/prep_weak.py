"""C tables reproducing the Python light run exactly: filters mod 8,9,25,49,13,11 only, cut k=5/2."""
import sys
import p13reduce as R
from p13arms import Eq
from prep import halves, write
E = Eq(R.A, R.B, 157, (5, 2))
for arm, ai in (('r', 0), ('t', 1)):
    groups = [(m, R.proj[m][ai]) for m in (8, 9, 25, 49, 13, 11)]
    M, a, b = halves(groups)
    write(f"weak_{arm}.txt", R.A, R.B, 157, E.c, E.y, arm, M, a, b, [])
    print(arm, "M", M, len(a)*len(b))
