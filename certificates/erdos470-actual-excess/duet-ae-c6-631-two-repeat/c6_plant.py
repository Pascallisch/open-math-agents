# AE-C6 (base 317^4 * 631) planted control in the form Posca describes: for a chosen Q = 317^4 * prod(s) * X^a * Y^b, take
# alpha = sigma(Q)^(-1) mod Q, beta = (alpha sigma(Q) - 1)/Q, c = 1, so that alpha sigma(Q) = beta Q + c holds exactly.
# The node arithmetic is that of the real target with (104, 105, 157) replaced by (alpha, beta, c).
import sys
from math import gcd
import gmpy2
sys.set_int_max_str_digits(0)
def sig(p, a): return (p**(a + 1) - 1) // (p - 1)
S4 = sig(317, 4) * 632   # AE-C6: sigma(317^4 * 631)
def plant(pre, X, a, Y, b):
    Q = 317**4 * 631 * X**a * Y**b; sQ = S4 * sig(X, a) * sig(Y, b)
    for s in pre: Q *= s; sQ *= s + 1
    assert gcd(sQ, Q) == 1
    alpha = int(gmpy2.invert(sQ, Q)); beta = (alpha * sQ - 1) // Q; c = 1
    assert alpha * sQ == beta * Q + c
    A = alpha * S4; B = beta * 317**4 * 631
    for s in pre: A *= s + 1; B *= s
    return A, B, c
def check(pre, X, a, Y, b):
    A, B, c = plant(pre, X, a, Y, b)
    A1, B1 = A * sig(X, a), B * X**a; d1 = B1 - A1; k = A1 - d1 * (Y - 1)
    T1 = d1 > 0 and 0 < k < d1 and B1 // d1 == Y and k * sig(Y, b - 1) == d1 + c and k * Y**b == A1 + c * (Y - 1)
    D = A * X * Y - B * (X - 1) * (Y - 1)
    T3 = (D * X**a - A * Y) * (D * Y**b - A * X) == A * A * X * Y + D * (c * (X - 1) * (Y - 1) - A)
    # stabilisation: Y_aa for aa = 2..40, limit L, and whether the planted Y is the stable value
    Ys = [ (B * X**aa) // (B * X**aa - A * sig(X, aa)) for aa in range(2, 41)]
    num, den = B * (X - 1), B * (X - 1) - A * X
    Ystar = (num - 1) // den
    return dict(T1=T1, T3=T3, D_sign=(D > 0) - (D < 0), Y_a_first=Ys[:4], nondecr=Ys == sorted(Ys), Ystar=Ystar,
                ends_at_Ystar=Ys[-1] == Ystar, planted_a_gives_Y=Ys[a - 2] == Y)
if __name__ == '__main__':
    cases = [([967, 991, 997, 1033, 1051, 1087], 2179, 2, 5437, 4),   # Posca's hand-checkable case
             ([967, 991, 997, 1033, 1051, 1087], 2179, 3, 5437, 2),
             ([967, 997, 1033, 1093, 1117, 1153], 1171, 2, 3001, 3),
             ([991, 1033, 1051, 1087, 1093, 1117], 1201, 5, 1213, 2)]
    for cs in cases: print(cs, check(*cs))
