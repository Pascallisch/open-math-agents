"""Verify adjacent fractions and complete the prime and size bounds for three fresh powers."""
from fractions import Fraction
from math import prod
import json
from pathlib import Path
import sys

sys.set_int_max_str_digits(0)
root = Path(__file__).resolve().parent
rows = {c['target']: c for c in json.loads((root/'bracket-controls.json').read_text()) if c['direction']=='deficient'}

def interval(pair, target, limit):
    lo, hi = (Fraction(*v) for v in pair)
    assert lo < target < hi
    assert max(lo.denominator, hi.denominator) <= limit < lo.denominator + hi.denominator
    assert hi.numerator * lo.denominator - lo.numerator * hi.denominator == 1
    return lo, hi

def digits(n):
    return len(str(n))

def run(card):
    E = card['E']
    row = rows[E]
    V = prod(p**a for p,a in row['factors'])
    S = prod((p**(a+1)-1)//(p-1) for p,a in row['factors'])
    assert S == prod(row['outputs']) and 0 < E < S < 2*V
    D = 2*V-S
    R = Fraction(2*V,D)
    L = int(R)+1
    assert S*((L-1)**2+L) > 2*V*(L-1)**2
    P = int(3*R)
    Q = int(2*R*(L-1)/(L-R))
    assert [L,P,Q] == card['first_two_box']
    lower, upper = interval(card['pair_neighbors'],R,P+Q-1)
    # If the two-prime saturated prefix were abundant, the deficiency of
    # the actual prefix forces a fraction strictly between lower and R.
    assert 2*S < (R-lower)*D*L**6
    B = int(R*P/(upper-R))
    assert B == card['third_prime_upper']
    triple_limit = P*Q + (P+Q)*B
    low3, _ = interval(card['triple_neighbors'],R,triple_limit)
    def error(e):
        return R*(Fraction(3*S,D*L**(e+1))+Fraction(E,D*L**(3*e)))
    cutoff = next(e for e in range(6,60,2) if error(e) < R-low3)
    assert cutoff == card['excluded_if_every_exponent_at_least'] == 18
    # Both first exponents >=6. The saturated numerator K is a positive
    # integer. After multiplying its upper bound by the smallest power
    # Z, the triple loss has at most three terms, each at most 1/L.
    three_base_product = P*Q*B
    z1 = (3*S*three_base_product)//L + E*three_base_product//L**4 + 1
    U = V*z1
    # Two remaining bases are bounded by Q,B. The smaller POWER is z2.
    z2 = 2*U*(Q+B)+E*Q*B//L**2
    W = U*z2
    high_N = W*(2*W+E*(B-1))
    # At least one of the first two exponents <=4. Absorb it first.
    C = V*Q**4
    B_small = 2*C*Q
    # Negative saturated deficiency H: preceding W < 2C^2.
    W_neg = 2*C*C
    negative_N = 2*(1+E)*W_neg**2
    # Positive H: r < 2CQ, and the other two powers satisfy an exact
    # bilinear identity and the remaining terminal prime identity.
    Z = 2*C*(Q+B_small)+E*Q*B_small//L**2
    W_pos = C*Z
    positive_N = W_pos*(2*W_pos+E*(B_small-1))
    max_N = max(high_N,negative_N,positive_N)
    exp = 0
    # N>=V L^a for each individual fresh exponent a.
    cap = max_N//V
    while cap>=L**2:
        cap//=L**2
        exp+=2
    return dict(E=E,small_exponent_at_most=cutoff-2,
                first_prime_digits=digits(P), second_prime_digits=digits(Q),
                largest_prime_digits_if_first_two_exponents_ge_6=digits(B),
                largest_prime_digits_all_cases=digits(max(B,B_small,2*W_neg)),
                digits_high_case=digits(high_N),digits_negative_case=digits(negative_N),
                digits_positive_case=digits(positive_N),total_decimal_digits_at_most=digits(max_N),
                each_fresh_exponent_at_most=exp)

for card in json.loads((root/'team-farey.json').read_text()):
    print(json.dumps(run(card),sort_keys=True))
