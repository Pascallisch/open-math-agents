"""Check the exact spread inequalities by integer-valued Newton interpolation."""
from itertools import product
from math import comb


def numerators(singleton_position, reverse, base, small_gap, excess_gap):
    x = 2 + base
    a = 2 + small_gap
    b = a + excess_gap
    if reverse:
        a, b = b, a
    primes = [x, x + a, x + a + b]
    pi = primes.pop(singleton_position)
    u, v = primes
    width = a + b
    sigma = (pi + 1) * (u*u + u + 1) * (v*v + v + 1)
    proper = sigma - pi*u*u*v*v
    residual = 5 * (pi + u + v + 4) * proper - 45 * sigma + 36
    upper = 10 * width**2 * proper - 3 * x * residual
    lower = 2 * (x + width) * residual - 5 * (width - 3)**2 * proper
    g = (pi + u + v + 4) * proper - 9 * sigma
    return upper, lower, 2 * width**2 * proper - 3*x*g, 2*(x+width)*g - (width-3)**2*proper


def mixed_difference(values, orders, which):
    total = 0
    i, j, k = orders
    for a, b, c in product(range(i+1), range(j+1), range(k+1)):
        term = comb(i,a) * comb(j,b) * comb(k,c) * values[a,b,c][which]
        total += (-1)**(i+j+k-a-b-c) * term
    return total


def main():
    # Highest total degree is six: cancellation removes the degree five term in sigma - k.
    orders = [v for v in product(range(7), repeat=3) if sum(v) <= 6]
    assert len(orders) == 84
    for pos, rev in product(range(3), (False, True)):
        values = {v: numerators(pos, rev, *v) for v in orders}
        for which, name in enumerate(('deficient upper', 'deficient lower', 'general upper', 'general lower')):
            differences = [mixed_difference(values, t, which) for t in orders]
            assert values[0,0,0][which] > 0 and min(differences) >= 0
            print(pos, int(rev), name, 'constant', differences[0],
                  'positive coefficients', sum(a > 0 for a in differences),
                  'out of', len(orders))
    # Residues: the values for C, pi, u, v modulo the indicated prime power.
    for m in (2, 5, 9):
        residues = set()
        for c, pi, u, v in product(range(m), repeat=4):
            if m == 2 and any(z % 2 == 0 for z in (c,pi,u,v)):
                continue
            if m == 5 and c not in (1, 4):
                continue
            if m == 9 and (c or pi % 3 != 1 or u % 3 != 2 or v % 3 != 2):
                continue
            k = pi*u*u*v*v
            sigma = (pi+1)*(u*u+u+1)*(v*v+v+1)
            if (2*c*k - (2*c-5)*sigma - 4) % m == 0:
                residues.add((5*(pi+u+v+4)-18*c) % m)
        assert residues == {2:{1}, 5:{2,3}, 9:{0}}[m]
        print('modulus', m, 'allowed', sorted(residues))


if __name__ == '__main__':
    main()
