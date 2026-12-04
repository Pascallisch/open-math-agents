"""Check the residue disks, the nonrational Weierstrass lift and the differential."""
from sympy import Matrix, Poly, isprime, symbols

x = symbols("x")
f = Poly(sum(x**j for j in range(14)) - 2*x, x)
g = Poly(2**13 * f.as_expr().subs(x, x/2), x)
assert f.is_irreducible and g.is_irreducible
assert isprime(61) and isprime(10753384771)
assert f.discriminant() == 2**12 * 61 * 10753384771
assert g.discriminant() % 3
affine = [(a, b) for a in range(3) for b in range(3) if (b*b - g.eval(a)) % 3 == 0]
assert affine == [(1, 1), (1, 2), (2, 0)]
assert g.eval(-2) == 128**2
residue = 2
power = 3
for _ in range(8):
    lifts = [residue + j*power for j in range(3) if g.eval(residue + j*power) % (3*power) == 0]
    assert len(lifts) == 1
    residue, power = lifts[0], 3*power
print("affine disks", affine, "and infinity; Weierstrass root", residue, "mod", power)
rows = Matrix([[1, 2, 2, 2, 2, 2], [0, 2, 0, 1, 1, 0], [1, 1, 1, 0, 1, 2]])
from itertools import combinations
assert any(rows[:, cols].det() % 3 for cols in combinations(range(6),3))
omega = [1, 1, 1, 0, 1, 1]
assert all(int(v) % 3 == 0 for v in rows * Matrix(omega))
for a in (1, 2):
    assert sum(c * a**j for j, c in enumerate(omega)) % 3
assert omega[-1] % 3 and g.diff().eval(2) % 3
print("three independent tangent rows; annihilator nonvanishing in all four disks")
