# Positive controls for c6_term.terminal (base 317^4 * 631, four singletons): planted Q in Posca's alpha, beta, c = 1 form (c5_plant.plant); the terminal,
# run unchanged at the planted six-prefix node with K = 1, must report the planted (X, a, Y, b).
import c6_term as t
from c6_plant import plant
cases = [([967, 991, 997, 1033], 2179, 2, 5437, 4),
         ([967, 991, 997, 1033], 2179, 3, 5437, 2),
         ([967, 997, 1033, 1093], 1171, 2, 3001, 3),
         ([991, 1033, 1051, 1087], 1201, 5, 1213, 2),
         ([967, 991, 997, 1033], 1999, 7, 2003, 3),
         ([1051, 1087, 1093, 1117], 947, 2, 953, 2)]
t.K = 1
for pre, X, a, Y, b in cases:
    A, B, c = plant(pre, X, a, Y, b)
    st = dict(X=0, Xskip=0, eq=0, a_steps=0, GAP=0, pairs=0, R0=0, amax=0); hits = []
    t.terminal(A, B, set(pre), st, hits)
    print(pre, (X, a, Y, b), 'found:', (X, a, Y, b) in hits, 'hits:', hits, st)
