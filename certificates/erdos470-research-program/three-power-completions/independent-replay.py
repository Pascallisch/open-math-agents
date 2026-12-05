"""Independent integer audit. Input only the two old factorizations, not any Farey card."""
from pathlib import Path
from math import prod
import json
import sys

sys.set_int_max_str_digits(0)
root = Path(__file__).resolve().parent


def farey_bracket(n, d, cap):
    lo, ld, hi, hd = 0, 1, 1, 0
    while ld + hd <= cap:
        below = n*ld - d*lo
        above = d*hi - n*hd
        assert below > 0 and above > 0 and above != below
        if below > above:
            step = (below-1)//above
            if hd:
                step = min(step,(cap-ld)//hd)
            lo, ld = lo+step*hi, ld+step*hd
        else:
            step = min((above-1)//below,(cap-hd)//ld)
            hi, hd = hi+step*lo, hd+step*ld
        assert step >= 1
    assert hi*ld-lo*hd == 1 and 0 < ld <= cap and 0 < hd <= cap < ld+hd
    return lo, ld, hi, hd


def digit(n):
    return len(str(n))


def run(row):
    E = row['target']
    V = prod(p**k for p,k in row['factors'])
    S = prod(sum(p**i for i in range(k+1)) for p,k in row['factors'])
    assert S == prod(row['outputs'])
    A = 2*V
    D = A-S
    L = A//D+1
    P = 3*A//D
    Q = 2*A*(L-1)//(D*L-A)
    assert S*((L-1)**2+L)>A*(L-1)**2 and L <= P <= Q
    lo,ld,hi,hd = farey_bracket(A,D,P+Q-1)
    neg_gap = A*ld-D*lo
    assert 2*S*ld < neg_gap*L**6
    B = A*P*hd//(D*hi-A*hd)
    assert Q <= B
    l3,d3,_,_ = farey_bracket(A,D,P*Q+(P+Q)*B)
    G = A*d3-D*l3
    hits = [e for e in range(2,32,2)
            if A*d3*(3*S*L**(2*e-1)+E) < G*D*L**(3*e)]
    assert hits == list(range(18,32,2))

    # Keep one total numerator before flooring the least-power estimate.
    k = P*Q*B
    z = (3*S*k*L**3+E*k)//L**4
    u = V*z
    m = 2*u*(Q+B)+E*Q*B//L**2
    w = u*m
    high = w*(2*w+E*(B-1))

    c = V*Q**4
    wminus = 2*c*c
    negative = 2*(1+E)*wminus*wminus
    bplus = 2*c*Q
    mplus = 2*c*(Q+bplus)+E*Q*bplus//L**2
    wplus = c*mplus
    positive = wplus*(2*wplus+E*(bplus-1))
    bound = max(high,negative,positive)
    e = 0
    while V*L**(e+2) <= bound:
        e += 2
    ranks = len(row['factors'])
    print(f'E={E} rank={ranks} first two prime digits={digit(P)}/{digit(Q)}, all-high third={digit(B)}')
    print(f'  min exponent <= {hits[0]-2}, total digits by case={digit(high)}/{digit(negative)}/{digit(positive)}')
    print(f'  largest prime in all cases <= {digit(max(B,bplus,2*wminus))} digits, all fresh exponents <= {e}')
    assert (digit(high),digit(negative),digit(positive),e) == (
        (13082,7151,10968,194) if E==7 else (16383,9044,13904,174))


if __name__ == '__main__':
    data = json.loads((root/'bracket-controls.json').read_text())
    for row in data:
        if row['direction']=='deficient':
            run(row)
