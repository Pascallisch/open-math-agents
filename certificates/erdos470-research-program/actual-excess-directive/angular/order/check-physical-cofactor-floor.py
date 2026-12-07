"""Uniform actual-excess floors for the exterior cofactor of a fixed prime-power prefix."""
from math import gcd, prod
from fractions import Fraction

blocks = [(3, 2), (5, 1), (7, 1), (317, 4), (967, 1), (991, 1), (997, 1),
          (1033, 1), (1051, 1), (1087, 1), (1951, 1), (68311, 1), (173592403, 1)]
x = 88494327859513
V = prod(p**a for p, a in blocks)
sigma_v = prod(sum(p**j for j in range(a + 1)) for p, a in blocks)
U = 100088415978312721
floors = {
    630: 1301721088135499248168894707573075963022345323158603359554877,
    942: 2249424617436771153719537989596098186945696309716766135217665,
}
D = 2 * V * (x - 1) - sigma_v * x
assert D > 0 and Fraction(2 * V * (x - 1), D) < U
assert 6 * U**3 < floors[630] < floors[942]

for E, floor in floors.items():
    assert sum(x**i for i in range(9)) > 2 * V * floor + x * E
    for height in range(1, 8):
        H = V * x**height
        sigma = sigma_v * sum(x**i for i in range(height + 1))
        common = gcd(2 * H, sigma)
        if E % common:
            print(E, height, 'excluded by gcd', common)
            continue
        modulus = sigma // common
        residue = (-E // common) * pow(2 * H // common, -1, modulus) % modulus
        assert (2 * H * residue + E) % sigma == 0
        assert residue >= floor
        if height == 1:
            assert residue == floor
        print(E, height, 'least cofactor residue', residue)
