"""Independent integer reconstruction of the director's seven December 7 certificates."""
import hashlib
import json
from math import gcd, isqrt, prod
from pathlib import Path


def trial_factors(n):
    result = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            result[d] = result.get(d, 0) + 1
            n //= d
        d += 1
    if n != 1:
        result[n] = 1
    return result


data = Path(__file__).resolve().parents[2] / "actual-excess-directive/angular/order/literal-four.json"
payload = data.read_bytes()
assert hashlib.sha256(payload).hexdigest() == "9b62d0ac5931a0549619e66252dafbedd5843e3ef2d2f25b6d251dd8f0571e51"
cases = {}
for row in json.loads(payload):
    a, c, coins = row["a"], row["c"], row["divisors"]
    assert (a, c) not in cases
    s_num = 2*a*(a + 46) + 1383
    assert s_num % 3 == 0
    s = s_num // 3
    root = (s + 1) // 2
    kernel = prod(r for r, h in trial_factors(root).items() if h % 2 == 1)
    assert isqrt(kernel * root)**2 == kernel * root
    mid = 3*s - 14
    ext = (mid - a, mid, mid + a + 46)
    assert all(trial_factors(r) == {r: 1} for r in ext)
    assert gcd(root*kernel*c, prod(ext)) == 1
    normalized_excess = s * prod(r + 1 for r in ext) - 2*root*prod(ext)
    assert normalized_excess == s + 3409
    base = root * kernel * c*c * prod(ext)
    target = kernel * c*c * normalized_excess
    assert len(coins) == len(set(coins))
    assert sum(coins) == target and all(0 < d < base and base % d == 0 for d in coins)
    cases[a, c] = (root, kernel, s)
    print(a, c, len(coins), target, "kernel", kernel)
assert set(cases) == {(42,1), (482,1), (572,7), (572,3221), (572,121), (662,37), (662,47)}

# A forced prime r divides D=h B^2 at positive valuation and is absent from h.
for a, source, height, c in ((572,11,2,7), (572,11,4,3221), (662,47,2,37)):
    root, kernel, s = cases[a, c]
    source_valuation = trial_factors(root*kernel)[source]
    assert source_valuation == 2
    sigma_block = sum(source**j for j in range(height + 1))
    assert trial_factors(c) == {c: 1}
    assert sigma_block % c == 0 and gcd(c, s*kernel) == 1
    print(a, "supplier", source, "height", height, "sigma", sigma_block, "forces", c)
print("All seven physical targets and the three exhaustive valuation alternatives verified.")
