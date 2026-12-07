"""Direct integer replay for the Max-to-Terra singleton and repeated-block records."""

import json
import sys
from math import gcd, isqrt, prod
from pathlib import Path

data = json.loads(Path(__file__).with_name("singleton-product-parameters.json").read_text())


def prime(n, k=0, a=0):
    if not k:
        assert 2 <= n < 10**8 and all(n % p for p in range(2, isqrt(n) + 1))
        return
    power = 17**k
    assert n % power == 1 and pow(a, n - 1, n) == 1
    assert gcd(pow(a, (n - 1) // 17, n) - 1, n) == 1
    if power**2 <= n:
        assert power**3 > 8 * n
        product, total = divmod((n - 1) // power, power)
        disc = total**2 - 4 * product
        assert disc < 0 or isqrt(disc)**2 != disc


def gaussian_power(pair, exponent, modulus):
    def multiply(v, w):
        a, b = v
        c, d = w
        return ((a*c - b*d) % modulus, (a*d + b*c) % modulus)

    answer = (1, 0)
    while exponent:
        if exponent & 1:
            answer = multiply(answer, pair)
        pair = multiply(pair, pair)
        exponent //= 2
    return answer


z = 2**607 - 1
lucas = 4
for _ in range(605):
    lucas = (lucas**2 - 2) % z
assert lucas == 0
for base in (317, 631, 22171):
    prime(base)
v = 317**4 * 631 * 22171 * z
marked = 104 * sum(317**i for i in range(5)) * 632
singleton_output = 22172 * (z + 1)
conductor = marked * singleton_output
assert conductor == 2**615 * 11 * 13 * 23 * 79 * 241 * 311 * 2961121
for modulus, root in [(8, 1), (11, 1), (13, 4), (23, 1), (79, 36),
                     (241, 9), (311, 61), (2961121, 573840)]:
    assert (105 * v * root**2 + 157) % modulus == 0
    if modulus > 8:
        prime(modulus)
print("Mersenne terminal, singleton factors and all local square roots checked")
dfield = 157 * 105 * v
prime(5023)
assert 953**2 + 953 + 1 == 181 * 5023
assert pow(-dfield, (5023 - 1) // 2, 5023) == 5022
local = 128 * 105 * 13 * 157 * 317**5 * 631**2
for direction, p, k, a in data["terminal_square_certificates"]:
    primes = []
    for base, exponent, witness in data["square_prime_certificates"] + [[p, k, a]]:
        prime(base, exponent, witness)
        primes.append(base)
    assert len(primes) == len(set(primes)) and min(primes) > 942
    assert all(v % q for q in primes)
    q = v * prod(s**2 for s in primes)
    sig = (conductor // 104) * prod(s**2 + s + 1 for s in primes)
    f = 104 * sig - 105 * q - 157
    e = 624 * sig - 630 * q
    forced, remainder = divmod(105 * q + 157, marked)
    genuine = sig // (marked // 104)
    assert len(str(q)) == 3337 and f * direction < 0 and e == 942 + 6*f
    assert gcd(q, sig) == gcd(sig, 105*157) == 1 and f % local == 0
    assert remainder == 0 and forced % singleton_output == 0
    assert genuine - forced == f // marked
    assert gcd(forced, 953**2 + 953 + 1) == gcd(forced, p**2 + p + 1) == 1
    digits = len(str(q // abs(f))) - 1
    assert digits == (572 if direction < 0 else 571)
    if "--full" in sys.argv[1:]:
        print(f"Q = {q}\nF = {f}\nE(315Q) = {e}")
    if e > 0:
        assert 624 * (sig // (p**2+p+1)) * (p+1) > 630 * (q//p)
    print(f"Q digits 3337, F sign {-direction:+}, |F|/Q < 10^-{digits}, "
          "full singleton output divides formal sigma; first and last square gcds 1")
print("953 square output has inert prime 5023; positive candidate remains abundant after one deletion")

y = data["norm_y"]
t = dfield*y*y - 1
a = data["norm_witness"]
inv = pow(a*a+1, -1, t)
g = ((a*a-1)*inv % t, 2*a*inv % t)
assert t % 4 == 3 and (t+1) % z == 0 and (z-1)**2 > t
assert gaussian_power(g, t+1, t) == (1, 0)
real, imag = gaussian_power(g, (t+1)//z, t)
assert gcd(t, real-1, imag) == 1
out = t*t+t+1
assert out == t*t+dfield*y*y and gcd(t*y*dfield, out) == 1
assert ((t*pow(y, -1, out))**2 + dfield) % out == 0
small_product = 1
small_output = 1
for s, factors in data["compatible_small_squares"]:
    prime(s)
    assert prod(factors) == s*s+s+1
    for ell in factors:
        prime(ell)
        assert pow(-dfield, (ell-1)//2, ell) == 1
    small_product *= s
    small_output *= s*s+s+1
assert gcd(out, conductor*small_output) == 1
prefix = v*(small_product*t)**2
prefix_output = conductor*small_output*out
assert gcd(prefix, prefix_output) == gcd(prefix_output, 105*157) == 1
r = pow(105*v*small_product*y, -1, out)
assert (105*prefix*r*r+157) % out == 0
print(f"norm prime t = {t}")
print(f"norm square output digits {len(str(out))}, Gaussian witness {a}, "
      f"all seven compatible small squares and the {len(str(prefix_output))}-digit modulus verified")
