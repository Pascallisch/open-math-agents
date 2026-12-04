"""Direct integer certificates for the exceptional progression and supplier identities."""
from math import isqrt

q = 409
assert all(q % d for d in range(2, isqrt(q) + 1))
assert pow(3,204,q) == 1
assert all(pow(3,204//v,q) != 1 for v in (2,3,17))
assert (2 * pow(3,61,q) - 5) % q == 0
modulus = q*q
assert pow(5,q-1,modulus) == pow(2,q-1,modulus) == 63805
assert pow(3,q-1,modulus) == 89163
assert (89163-1) % q == 0 and 89163 != 1
lifts = [ell for ell in range(61,204*q,204)
         if (2*pow(3,ell,modulus)-5) % modulus == 0]
assert lifts == [61*q]
for length in (3,5,7,11,13,17,19,23,29,31):
    power = 3**(length-1)
    r = (3*power-1)//2
    h = 6*power-5
    shift = power*h+1
    assert 2*r*r <= shift < 3*r*r
    assert (8*r-1)**2 == 24*shift+1
    assert h % 24 == 1 and (8*power-4) % 8 == 4
print('order 204; unique lift', lifts[0], 'modulo',204*q)
print('ten geometric controls passed; these controls do not assert the sigma equation')
