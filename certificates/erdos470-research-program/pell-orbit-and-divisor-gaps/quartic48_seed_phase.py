"""Replay a fourth-power obstruction from one integral norm-five seed."""

import json
from math import isqrt
from pathlib import Path

from sympy import sqrt_mod


def signed_terminal_ratios(prime, seed_u, seed_y):
    """The split terminal field has four signed targets at these primes."""
    imag = int(sqrt_mod(-1, prime))
    root_two = int(sqrt_mod(2, prime))
    root_twenty_two = int(sqrt_mod(22, prime))
    assert imag**2 % prime == prime - 1
    assert root_two**2 % prime == 2 and root_twenty_two**2 % prime == 22
    seed_inverse = pow(seed_u + imag * seed_y, -1, prime)
    pairs = []
    for radical in (root_twenty_two, -root_twenty_two):
        u = (2 + radical) * pow(3, -1, prime) % prime
        y0 = (u - 2) * pow(root_two, -1, prime) % prime
        for y in (y0, -y0 % prime):
            assert (u*u + y*y - 5) % prime == 0
            assert (6*u*u - 8*u - 12) % prime == 0
            ratio = (u + imag*y) * seed_inverse % prime
            pairs.append((u, y, ratio))
    assert len(set((u, y) for u, y, ratio in pairs)) == 4
    return pairs


def fixed_control():
    source = Path(__file__).with_name("norm-five-seed.json")
    data = json.loads(source.read_text())
    t, w, u = (data[name] for name in ("t", "w", "U"))
    y = isqrt((u*u - 5) // t)
    assert u*u - t*y*y == 5 and t == 4*w - 1
    assert t % 120 == 91 and w % 16 == 9 and u % 60 == 36

    # At t = 1 mod 5, d² - t b² = -2 gives d² = 4, b² = 1.
    # Evaluate the fundamental unit d²+1 + db√t at both split places.
    unit_images = set()
    for d in range(5):
        for b in range(5):
            if (d*d - t*b*b + 2) % 5 == 0:
                for lift in (-1, 1):
                    image = (d*d + 1 + d*b*lift) % 5
                    assert pow(image, 2, 5) == 4
                    unit_images.add(image)
    assert unit_images == {2, 3}
    n_residues = [n for n in range(4) if any(pow(g, n, 5) == 1 for g in unit_images)]
    assert n_residues == [0]

    tests = []
    for _, _, ratio in signed_terminal_ratios(w, u, y):
        # At a split terminal prime with (2/w)=1 each image of the unit is
        # a square, hence every allowed fourth power must be an eighth power.
        tests.append([pow(ratio, (w-1)//order, w) == 1 for order in (2, 4, 8)])
    classes = sorted(sum(row) for row in tests)
    assert classes == [0, 0, 2, 2] and not any(row[-1] for row in tests)
    return {
        "exceptional_t_decimal_digits": len(str(t)),
        "terminal_w_decimal_digits": len(str(w)),
        "seed_u_decimal_digits": len(str(u)),
        "seed_u_mod_60": u % 60,
        "unit_images_mod_5": sorted(unit_images),
        "required_index_mod_4": n_residues,
        "terminal_relative_power_depths": classes,
        "compatible_terminal_points": 0,
    }


if __name__ == "__main__":
    print(json.dumps(fixed_control(), indent=2))
