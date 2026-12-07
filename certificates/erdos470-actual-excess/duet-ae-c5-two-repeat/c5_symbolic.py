# AE-C5 (Claude Duet): independent derivation of the two-repeat terminal for Q = 317^4 X^a Y^b s1..s6 (631 absent),
# target A sigma(X^a) sigma(Y^b) = B X^a Y^b + K with prefix node A = 104 sigma(317^4) prod(s+1), B = 105*317^4*prod(s),
# K = 157 (a planted control uses another K).  Derivations (proofs in the README):
#  T1 (one repeated block Y^b after a node (A', B'), b >= 2):  with d' = B' - A' and k = A' - d'(Y-1),
#        B' = d' Y + k,  k Y^b = A' + K (Y-1),  k sigma(Y^(b-1)) = d' + K.
#     When 0 < k < d' (true for K = 157 and b >= 2 at every node with d' > 0, see README) Y = floor(B'/d').
#  T2 (free exponent of X):  Y_a = floor(B sigma... ) with A'_a = A sigma(X^a), B'_a = B X^a; B'_a/d'_a increases with a
#        and tends to L = B(X-1)/(B(X-1) - A X) from below, so Y_a is nondecreasing and ends at the largest integer < L.
#  T3 (fixed pair X < Y, z = X^a, w = Y^b):  with D = A X Y - B (X-1)(Y-1),
#        (D z - A Y)(D w - A X) = A^2 X Y + D (K (X-1)(Y-1) - A);  D = 0 is impossible for a, b >= 1 when A > K(X-1)(Y-1)... see README.
import random, sys
from fractions import Fraction
sys.set_int_max_str_digits(0)
S4 = 1 + 317 + 317**2 + 317**3 + 317**4
def sig(p, a): return (p**(a + 1) - 1) // (p - 1)
def node(ss):
    A = 104 * S4; B = 105 * 317**4
    for s in ss: A *= s + 1; B *= s
    return A, B
ok = True
# T3 as a polynomial identity: random integers
for _ in range(2000):
    A, B, X, Y, K = [random.randrange(1, 10**12) for _ in range(5)]
    a, b = random.randrange(1, 6), random.randrange(1, 6)
    z, w = X**a, Y**b
    D = A*X*Y - B*(X - 1)*(Y - 1)
    lhs_eq = A*(X*z - 1)*(Y*w - 1) - B*(X - 1)*(Y - 1)*z*w - K*(X - 1)*(Y - 1)   # (X-1)(Y-1) * [A s(X^a) s(Y^b) - B X^a Y^b - K]
    ident = (D*z - A*Y)*(D*w - A*X) - (A*A*X*Y + D*(K*(X - 1)*(Y - 1) - A))
    ok &= ident == D * lhs_eq       # the identity holds exactly when the equation does (D != 0)
print('T3: (Dz-AY)(Dw-AX) - RHS == D * (X-1)(Y-1)*(equation defect), 2000 random cases:', ok)
# Planted control (Posca's hand-checkable case): prefix [967,991,997,1033,1051,1087], X^a = 2179^2, Y^b = 5437^4.
pre = [967, 991, 997, 1033, 1051, 1087]; X, a, Y, b = 2179, 2, 5437, 4
A, B = node(pre)
K = A*sig(X, a)*sig(Y, b) - B*X**a*Y**b
print('planted K =', K, '(sign %s, digits %d)' % ('+' if K > 0 else '-', len(str(abs(K)))))
A1, B1 = A*sig(X, a), B*X**a; d1 = B1 - A1; k = A1 - d1*(Y - 1)
t1 = (B1 == d1*Y + k) and (k*Y**b == A1 + K*(Y - 1)) and (k*sig(Y, b - 1) == d1 + K)
print('T1 at the plant: d1 > 0:', d1 > 0, ' 0 < k < d1:', 0 < k < d1, ' identities:', t1, ' floor(B1/d1) == Y:', B1 // d1 == Y)
D = A*X*Y - B*(X - 1)*(Y - 1)
print('T3 at the plant: D =', D, ' identity:', (D*X**a - A*Y)*(D*Y**b - A*X) == A*A*X*Y + D*(K*(X - 1)*(Y - 1) - A))
# T2: Y_a sequence and its limit for the plant's X over a = 2..40, K-free.
L = Fraction(B*(X - 1), B*(X - 1) - A*X)
Ys = []
for aa in range(2, 41):
    Aa, Ba = A*sig(X, aa), B*X**aa; Ys.append(Ba // (Ba - Aa)); assert Fraction(Ba, Ba - Aa) < L
Ystar = (L.numerator - 1) // L.denominator
print('T2: L = %.6f, largest integer below L = %d, Y_a for a=2..12:' % (float(L), Ystar), Ys[:11], ' nondecreasing:', Ys == sorted(Ys), ' final == Ystar:', Ys[-1] == Ystar)
