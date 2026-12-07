"""Replay the mixed-height control from its literal prime powers."""
from math import gcd, lcm, prod

blocks = [(3, 2), (5, 1), (7, 1), (17, 1)]
number = prod(p**a for p, a in blocks)
outputs = [sum(p**i for i in range(a + 1)) for p, a in blocks]
sigma = prod(outputs)
excess = sigma - 2 * number
assert (number, outputs, excess) == (5355, [13, 6, 8, 18], 522)

for (prime, _), output in zip(blocks, outputs):
    sigma_deletion = (sigma - sigma // output) // prime
    assert sigma_deletion < 2 * (number // prime)

target = 2
retained = gcd(number, sigma - target)
carry = (excess - target) // retained
passing = [output for output in outputs if (2 * number + target) % output == 0]
assert (retained, carry, passing) == (5, 104, [13, 8])
assert lcm(*passing) == carry
for target in range(1, 2 * (number // 17) + 1):
    retained = gcd(5, sigma - target)
    carry = (excess - target) // retained
    for (prime, exponent), output in zip(blocks, outputs):
        local = (2 * number + target) % output == 0
        assert local == ((2 * (number // prime**exponent) + target * prime) % output == 0)
        assert local == (carry % (output // gcd(output, retained)) == 0)
        if local and carry:
            assert (gcd(retained, target) * abs(carry)) % output == 0
print('5355: actual excess 522, target 2, retained input 5, carry 104, passing outputs 13 and 8.')
print('Checked every target from 1 through 630 against all four individual outputs.')
