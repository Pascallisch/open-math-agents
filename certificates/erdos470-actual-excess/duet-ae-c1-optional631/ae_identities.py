# AE-C1 (Claude Duet): exact identities for the optional-631 branch of 104 sigma(Q) = 105 Q + 157, Q = T u v,
# u = 317^e, v = 631^f, prime bases of T > 942.  Symbolic check with sigma(u) = (317u-1)/316, sigma(v) = (631v-1)/630.
from sympy import symbols, expand, simplify, factor
T, u, v, A = symbols('T u v A')
L = 316*630
su = (317*u - 1)/316; sv = (631*v - 1)/630
D = A*317*631 - 105*T*L; J = 157*L - A
F = A*su*sv - (105*T*u*v + 157)                       # = 0 is the equation (A = 104 sigma(T))
# (1) L*F = D uv - 317 A u - 631 A v - J
print('(1)', simplify(expand(L*F) - (D*u*v - 317*A*u - 631*A*v - J)) == 0)
# (2) Codex factorization: (Du - 631A)(Dv - 317A) - (A^2 317 631 + D J) = D * (L*F)
lhs = (D*u - 631*A)*(D*v - 317*A) - (A**2*317*631 + D*J)
print('(2)', simplify(expand(lhs - D*L*F)) == 0)
# (3) right side simplifies: A^2 317 631 + D J = L (105 T A + 157 D)
print('(3)', simplify(expand(A**2*317*631 + D*J - L*(105*T*A + 157*D))) == 0)
# (4) on the equation, X = Du - 631A = (J + 317Au)/v = 316(98910 + A sigma(u))/v and Y = Dv - 317A = 630(49612 + A sigma(v))/u
X = D*u - 631*A; Y = D*v - 317*A
print('(4a)', simplify(expand(X*v - (J + 317*A*u) - (L*F))) == 0, simplify(expand((J + 317*A*u) - 316*(157*630 + A*su))) == 0)
print('(4b)', simplify(expand(Y*u - (J + 631*A*v) - (L*F))) == 0, simplify(expand((J + 631*A*v) - 630*(157*316 + A*sv))) == 0)
# (5) on the equation, D = A [157*317*631 + 105 T (317u + 631v - 1)] / (105 uvT + 157)   (so D > 0)
# check: D*(105uvT+157) - A*[...] is a multiple of F
expr = expand(D*(105*u*v*T + 157) - A*(157*317*631 + 105*T*(317*u + 631*v - 1)))
print('(5)', simplify(expr - expand(105*T*L*F)) == 0)
