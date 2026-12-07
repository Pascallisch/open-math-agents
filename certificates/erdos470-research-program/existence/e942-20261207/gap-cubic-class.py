"""All-height cubic obstruction for the integer N1 in the optional-631 branch."""

from math import gcd

cubes = {pow(x, 3, 13) for x in range(1, 13)}
assert cubes == {1, 5, 8, 12}
assert 317 % 13 in cubes and 631 % 13 == 7
assert pow(7, 8, 13) == 3906945 % 13 == 3
residues = set()
for f in (0, 1):
    coset = {(3 * pow(7, -f, 13) * x) % 13 for x in cubes}
    assert not coset & cubes
    residues.update(n for n in range(39) if n % 13 in coset and n * (f + 1) % 3 == 1)
    print("f mod 3", f, "N1 mod 3", pow(f + 1, -1, 3), "N1 mod 13", sorted(coset))
assert residues == {10, 16, 17, 20, 28, 32, 35, 37}
minimum = next(n for n in range(1, 1000, 2) if n % 39 in residues and gcd(n, 105 * 13 * 317 * 631) == 1)
assert minimum == 17
print("allowed N1 mod 39", sorted(residues), "smallest remaining positive odd unit", minimum)
# No assertion that the minimum is attained by an actual divisor sum.
