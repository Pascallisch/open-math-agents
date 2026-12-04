"""Check conductor seeds, overlaps and finite divisor-sum controls directly."""
from itertools import product
from math import prod


def mask_for(coins, upper):
    bits = 1
    truncation = (1 << (upper+1))-1
    for coin in sorted(set(coins)):
        if coin > upper:
            break
        bits |= (bits << coin) & truncation
    return bits


def covers(bits, low, high):
    assert 0 <= low <= high
    target = (1 << (high-low+1))-1
    return (bits >> low) & target == target


def geometric_grid(p, q, height, cap):
    for j in range(height+1):
        coin = q**j
        while coin <= cap:
            yield coin
            coin *= p


def conductor(p, q, height, start, digits):
    assert set(x % p for x in digits)==set(range(p))
    allowed = {0}
    for i in range(height+1):
        allowed.update({x+q**i for x in allowed})
    assert all(x in allowed for x in digits)
    end = p*start+max(digits)
    bits = mask_for(geometric_grid(p,q,height,end), end)
    assert covers(bits, start, end)
    print('Conductor base checked', (p,q,height), start, end)


def rectangle(powers, start, end):
    axes = [[p**i for i in range(e+1)] for p,e in powers]
    coins = [prod(v) for v in product(*axes)]
    assert len(coins)==len(set(coins))
    assert covers(mask_for(coins, end), start, end)
    print('Direct rectangle', powers, 'covers', start, 'through', end)


if __name__ == '__main__':
    conductor(3,5,2,23,[0,1,5])
    conductor(5,3,3,23,[0,1,12,3,4])
    conductor(5,7,3,1739,[0,1,7,8,49])
    # 3^8=6561 exceeds 23(5^3+1), and b=5 admits both j=0..2 and j=3..5.
    rectangle([(3,8),(5,5)], 23, 3**8*(1+5**3))
    # A different modest box checks the extra-prime step without a large bitset.
    rectangle([(3,4),(5,2)], 23, 81)
    rectangle([(3,4),(5,2),(7,2)], 23, 81)
    rectangle([(3,5),(5,2),(7,2)], 23, 243*(1+7+7**2))
