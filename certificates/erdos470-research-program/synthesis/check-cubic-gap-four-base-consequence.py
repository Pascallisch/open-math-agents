"""Exact integer comparisons for the four-prime cubic-gap deduction."""
assert 384 * 153849**4 > 385 * 153749**4
assert 196608 * 3201**3 * 100**4 < 1155 * 153749**4
assert [x for x in range(3202, 3205) if x % 36 in (0, 24)] == [3204]
print("Four-base lower bound 3204 verified on the allowed residue classes.")
