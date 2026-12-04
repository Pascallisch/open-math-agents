"""Direct modular obstructions and ternary lifting for the p=5 supplier."""
from math import isqrt

single = {
    5:(11,5), 13:(797161,5110), 17:(34511,3451), 29:(59,29),
    41:(83,41), 53:(107,53), 61:(603901,16775), 73:(11243,5621),
    89:(179,89), 101:(33034273,5505712), 109:(1091,109),
    113:(227,113), 137:(4933,274), 149:(7451,3725), 157:(9421,785),
    173:(347,173), 193:(6563,3281), 197:(9851,985),
}
paired = {37:(13097927,17189128703), 97:(76631,2549755542947), 181:(90863,890159)}

def lift(depth):
    residue, period = 1, 2
    for power in range(2, depth + 1):
        modulus = 3**power
        choices = [i for i in range(residue, residue + 3*period, period)
                   if pow(5, i, modulus) == 11 % modulus]
        assert len(choices) == 1
        residue = choices[0]
        period *= 3
    return residue, period

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

assert set(single) | set(paired) == {n for n in range(5,229,4) if prime(n)}
ell, period = lift(12)
assert (ell, period) == (126161, 354294)
for length, (q, d) in single.items():
    assert ((3**length-1)//2) % q == 0
    assert pow(5, period*d, q) == 1
    assert pow(2,d,q) != pow(5,(ell-1)*d,q), length
for length, moduli in paired.items():
    allowed = set(range(length))
    for q in moduli:
        assert ((3**length-1)//2) % q == 0 and (q-1) % length == 0
        g = (q-1)//length
        x = pow(5,g,q)
        assert pow(x,length,q) == 1
        allowed &= {i for i in range(length) if pow(x,i,q) == pow(2,g,q)}
    assert not allowed
ell, period = lift(228)
assert ell > 3*10**108
print('excluded', len(single)+len(paired), 'prime lengths below 229')
print('least positive exponent successor',ell,'modulo',period)
