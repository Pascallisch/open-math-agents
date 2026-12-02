"""Independent ordered support search for the coprime-to-30 abundancy thresholds."""
from math import gcd, isqrt, prod


SQUAREFREE_MINIMUM = int(
    "12762339794815303444137120710608622920405478374283599738065334180251604292497385620744958603240932267613817446662601119987458219848141659228603"
)
ODD_POWER_MINIMUM_RADICAL = int(
    "5257441112503691537227178684432787022694625633171471104947914802717409742904687"
)
PRIMES = tuple(p for p in range(7, 4000, 2)
               if all(p % d for d in range(2, isqrt(p) + 1)))


def ratio_pair(p, odd_powers):
    return (p, p-1) if odd_powers else (p+1, p)


def compatible(support):
    return all((q+1) % p for i, q in enumerate(support) for p in support[:i])


def search(odd_powers, width=None, budget=None):
    """Return a feasible support or exhaust it by branching on the next prime."""
    visits = 0

    def visit(allowed, chosen, numerator, denominator, size):
        nonlocal visits
        visits += 1
        if numerator > 2*denominator:
            return chosen
        a, b, lower_size = numerator, denominator, size
        suffix = []
        for q in allowed:
            if budget is not None and lower_size*q > budget:
                return None
            if width is not None and len(chosen) + len(suffix) >= width:
                return None
            suffix.append(q)
            u,v = ratio_pair(q, odd_powers)
            a *= u
            b *= v
            lower_size *= q
            if a > 2*b:
                break
        else:
            raise AssertionError("The finite prime list ended before a valid bound.")
        # A compatible suffix realizes both relaxation bounds at once.
        if compatible(suffix):
            return chosen + tuple(suffix)
        # Ordinary ascending inclusion/exclusion. Earlier choices have already
        # removed every later prime incompatible with a chosen factor.
        q, rest = allowed[0], allowed[1:]
        u,v = ratio_pair(q, odd_powers)
        take = tuple(p for p in rest if (p+1) % q)
        found = visit(take, chosen+(q,), numerator*u, denominator*v, size*q)
        if found is not None:
            return found
        return visit(rest, chosen, numerator, denominator, size)

    found = visit(PRIMES, (), 1, 1, 1)
    if found is not None:
        assert compatible(found)
        assert width is None or len(found) <= width
        assert budget is None or prod(found) <= budget
        parts = [ratio_pair(p, odd_powers) for p in found]
        assert prod(u for u,_ in parts) > 2*prod(v for _,v in parts)
    return found,visits


def sigma(p, exponent):
    return (p**(exponent+1)-1)//(p-1)


def check():
    for name, odd_powers, count, minimum in (
            ('squarefree', False, 61, SQUAREFREE_MINIMUM),
            ('odd powers', True, 38, ODD_POWER_MINIMUM_RADICAL)):
        for label, limits in (
                ('count minus one', {'width':count-1}),
                ('minimum product minus one', {'budget':minimum-1})):
            support, nodes = search(odd_powers, **limits)
            assert support is None
            print(name, label, 'excluded in', nodes, 'nodes')
        positive, nodes = search(odd_powers, width=count, budget=minimum)
        assert len(positive) == count and prod(positive) == minimum
        radical = prod(positive)
        # The squarefree sample itself is admissible. Exponent 81 gives an
        # actual abundant, coprime sample at the limiting 38-prime support.
        exponent = 81 if odd_powers else 1
        number = radical**exponent
        divisor_sum = prod(sigma(p,exponent) for p in positive)
        assert divisor_sum > 2*number and gcd(number,divisor_sum) == 1
        assert gcd(number,30) == 1
        print(name, 'positive control', len(positive), 'factors in', nodes,
              'nodes, radical', radical, 'common exponent', exponent)
        print('support', *positive)
        if odd_powers:
            # An optional smaller concrete sample on the same support.
            powers = (3,3,13,3,25,5,3,13,3,3,3,3) + (1,)*(count-12)
            number = prod(p**a for p,a in zip(positive,powers))
            divisor_sum = prod(sigma(p,a) for p,a in zip(positive,powers))
            assert len(str(number)) == 176
            assert divisor_sum > 2*number and gcd(number,divisor_sum) == 1
            print('mixed odd-exponent control', len(str(number)), 'decimal digits')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
