"""Check all one-block exact completions of every deletion of the baseline control."""
from pathlib import Path
from runpy import run_path

old = run_path(str(Path(__file__).with_name("abundance-control.py")))
bases = old["bases"]
T, S = old["verify"](bases)
target = 1
cases = 0
maximum = 0
matches = []
for omitted in bases:
    t = T//(omitted*omitted)
    s = S//(omitted*omitted+omitted+1)
    A = 77*t-64*s
    assert A > 0
    # If A(v-1) >= 64s, the limiting index stays below the target.
    bound = (77*t-1)//A
    maximum = max(maximum, bound)
    occupied = (set(bases) - {omitted}) | {67}
    for v in range(13,bound+1,2):
        if v in occupied or old["prime_factors"](v) != {v}:
            continue
        cases += 1
        # From 64s sigma(v^a) - 77t v^a = 1:
        coefficient = 77*t-v*A
        assert coefficient > 0
        rhs = 64*s+v-1
        if rhs % coefficient:
            continue
        power = rhs//coefficient
        exponent = 0
        while power % v == 0:
            power //= v
            exponent += 1
        if power == 1 and exponent > 0:
            matches.append((omitted,v,exponent))
assert not matches
print("Deficient deletions:", len(bases), "prime-base cases:", cases, "maximum base:", maximum)
print("Exact cofactor matches at any exponent:", len(matches))
