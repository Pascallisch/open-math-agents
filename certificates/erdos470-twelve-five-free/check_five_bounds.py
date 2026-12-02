"""Exact first-prime bound for Posca's five-prime extension of M, Python 3.8+."""
from math import gcd, isqrt

M = 49_766_871
S = 99_532_800
A = S // 6
B = M // 3

def permits(first):
    return S * (first + 1)**5 > 2 * M * first**5

def main():
    # If S*(a+1)>=2*M*a then appending a further prime already gives
    # positive excess at least S*(a+1)>6. It grows after each extension.
    lower = S // (2 * M - S) + 1
    # (a+1)/a decreases, so this necessary inequality is monotone.
    left, right = lower, 1_000_000
    assert permits(left) and not permits(right)
    while left < right:
        mid = (left + right + 1) // 2
        if permits(mid):
            left = mid
        else:
            right = mid - 1
    upper = left
    assert permits(upper) and not permits(upper + 1)
    prime = bytearray([1]) * (upper + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(upper) + 1):
        if prime[p]:
            prime[p*p::p] = bytes(1 + (upper-p*p)//p)
    eligible = [p for p in range(lower, upper + 1) if prime[p] and gcd(p + 1, B) == 1]
    assert (lower, upper, len(eligible), eligible[0], eligible[-1]) == (105662, 528307, 20533, 105667, 528299)
    # A*prod(p_i+1)=B*prod(p_i)+1. Since B=1 mod 3 and 4, prod(p_i)
    # is -1 mod 3 and -1 mod 4. At least one p_i=-1 in each modulus.
    # Each p_i+1 is even, one supplies an extra 2 and one supplies a 3.
    mod = 3 * 2**6 * A
    residue = -pow(B, -1, mod) % mod
    assert A % 12 == 0 and B % 12 == 1
    assert (mod, residue) == (3185049600, 3123026507)
    print('first_prime_candidates', len(eligible), 'min', eligible[0], 'max', eligible[-1])
    print('tail_product_residue', residue, 'mod', mod)

if __name__ == '__main__':
    main()
