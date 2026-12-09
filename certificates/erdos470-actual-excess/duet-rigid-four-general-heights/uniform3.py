"""Formal-Laurent proof data for the main step, terminal singleton, general early heights.
X = 1/x; U = S/H = 1 + 3X + kX^2 + hX^3 + u4 X^4 + ...; F = H*Phi + psi, psi = -3 W (x + P), W = 3(x - P) + 9 - k."""
import sympy as sp, sys
X, P, j, Dl, k, mS, Usym = sp.symbols('X P j Delta k m U')
h = (mS + k**2)/3
N = 9
u = list(sp.symbols('u4:%d' % (N+1)))
x = 1/X; d = 9 - k; L = P/3
W = 3*(x - P) + d
Wt = (L-1)*W + 9*L*(L-1) + j
Phi = sp.expand(18*((L-1)*Usym*(Wt+W) - L*Wt))
psi = sp.expand(-18*W*(L + (x-P)/6))
assert sp.expand(psi + 3*W*(x+P)) == 0
Useries = 1 + 3*X + k*X**2 + h*X**3 + sum(u[i]*X**(i+4) for i in range(N-3))
m = mS
phi = [sp.expand(Phi.coeff(P, i).subs(Usym, Useries)) for i in range(3)]
def lowcoeffs(e, shift, count):
    """coefficients of X^(t) for t = -shift .. -shift+count-1 of a Laurent polynomial e."""
    E = sp.expand(e*X**shift)
    return [sp.expand(E.coeff(X, t)) if t else sp.expand(E.subs(X, 0)) for t in range(count)]
def ratio(num, den, lo, hi):
    """Laurent coefficients of num/den for X^lo..X^hi; den = X^2*(2m + ...)."""
    s = sp.expand(sp.series(sp.expand(num*X**6)/sp.expand(den/X**2), X, 0, hi + 9).removeO())
    return {t: sp.factor(s.coeff(X, t + 8)) if t + 8 else sp.factor(s.subs(X, 0)) for t in range(lo, hi+1)}
assert lowcoeffs(phi[2], 0, 3) == [0, 0, 2*m] or sp.simplify(lowcoeffs(phi[2], 0, 3)[2] - 2*m) == 0
c1c2 = ratio(phi[1], phi[2], -2, 1)
c0c2 = ratio(phi[0], phi[2], -3, 1)
print("c1/c2:", c1c2); print("c0/c2:", c0c2)
assert c1c2[-2] == 0 and c0c2[-3] == 0
q1 = c1c2[-1]/X + c1c2[0]
q0 = c0c2[-2]/X**2 + c0c2[-1]/X + c0c2[0]
rho = sp.expand(2*m*c1c2[1]); rho1 = sp.expand(rho.coeff(j))
assert sp.expand(rho - rho1*j) == 0
Omega = sp.factor(rho1*m**2/54)
print("rho_1 = 54*Omega/m^2 with Omega =", Omega)

# ---- next-order (degenerate) case: impose Omega = 0 by solving for u5
u4, u5, u6 = u[0], u[1], u[2]
Om27 = sp.expand(27*Omega)
sol5 = sp.solve(Om27, u5)[0]
print("degenerate: u5 =", sp.factor(sol5))
phiD = [sp.expand(p.subs(u5, sol5)) for p in phi]
c1c2D = ratio(phiD[1], phiD[2], -2, 2)
c0c2D = ratio(phiD[0], phiD[2], -3, 0)
assert c1c2D[1] == 0
rhoP = sp.factor(2*m*c1c2D[2])
print("next-order: x^(n-2) coefficient of r1 = 2m*[X^2](c1/c2) =", rhoP)
q1D = c1c2D[-1]/X + c1c2D[0]
q0D = c0c2D[-2]/X**2 + c0c2D[-1]/X + c0c2D[0]
AD = sp.expand(P**2 + q1D*P + q0D)
PhijD = sp.expand(Phi.coeff(j).subs(Usym, Useries).subs(u5, sol5)); Phi0D = sp.expand(Phi.subs(j, 0).subs(Usym, Useries).subs(u5, sol5))
AjD = sp.expand(AD.coeff(j)); A0D = sp.expand(AD.subs(j, 0))
num, den = sp.fraction(sp.together((PhijD*A0D - AjD*Phi0D).subs(P, 1/X - Dl)))
print("denominator:", sp.factor(den))
Dp = sp.Poly(sp.expand(num*X**20), X, Dl)
print("Delta degree:", Dp.degree(Dl))
for b in range(Dp.degree(Dl) + 1):
    out = []
    for e in range(0, 80):
        c = Dp.coeff_monomial(X**e*Dl**b)
        if c != 0:
            out.append((e - 20, sp.factor(c/den.subs(X, 1)) if not den.has(X) else sp.factor(c)))
            if len(out) == 2: break
    print("E'_%d lowest:" % b, out); sys.stdout.flush()
