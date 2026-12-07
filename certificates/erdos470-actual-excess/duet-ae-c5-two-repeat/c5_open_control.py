# Positive controls for c5_open.open_node: planted Q = 317^4 * s1..s5 * s * X^a * Y^b (alpha, beta, c = 1 form),
# (generic node A S = B T + 1; the method uses only A, B, K), open_node run at that node with K = 1 must report the planted solution, in the HIGH part (X < Y < s) or LOW part.
import sys
from math import gcd
import gmpy2
import c5_open as o, c5_term as t
sys.path.insert(0, '../aec4')
from c5_plant import sig, S4
def plant5_small(s, X, a, Y, b):
    """smallest generic node: A S = B T + 1 with S = (s+1) sigma(X^a) sigma(Y^b), T = s X^a Y^b"""
    S = (s + 1) * sig(X, a) * sig(Y, b); T = s * X**a * Y**b
    A = int(gmpy2.invert(S, T)); B = (A * S - 1) // T
    return A, B
def plant5(pre5, s, X, a, Y, b):
    Q = 317**4 * s * X**a * Y**b; sQ = S4 * (s + 1) * sig(X, a) * sig(Y, b)
    for p in pre5: Q *= p; sQ *= p + 1
    assert gcd(sQ, Q) == 1
    al = int(gmpy2.invert(sQ, Q)); be = (al * sQ - 1) // Q
    A = al * S4; B = be * 317**4
    for p in pre5: A *= p + 1; B *= p
    return A, B
o.K = 1; t.K = 1
import c4_nine
def adm(v):
    p = int(gmpy2.next_prime(v - 1))
    while not c4_nine.ok_prime(p): p = int(gmpy2.next_prime(p))
    return p
cases = [([967, 991, 997, 1033, 1051], adm(104729), 1999, 2, 2003, 2),   # s largest (HIGH), admissible singleton s
         ([967, 991, 997, 1033, 1051], adm(7919), 1171, 3, 3001, 2),
         ([967, 991, 997, 1033, 1051], 1093, 2179, 2, 5437, 4)]     # s smallest (LOW)
for pre5, s, X, a, Y, b in (cases if __name__ == '__main__' else []):
    A, B = plant5_small(s, X, a, Y, b)
    st = o.new_st(); hits = []; low = []
    o.open_node(A, B, pre5, st, hits, low)
    tgt = (s, X, a, Y, b)
    print(pre5, tgt, 'HIGH found:', tgt in [tuple(int(v) for v in h) for h in hits],
          'LOW found:', any(l[0][-1] == s and tuple(int(v) for v in l[1:]) == (X, a, Y, b) for l in low),
          {k: v for k, v in st.items() if k != 'tstats'})
