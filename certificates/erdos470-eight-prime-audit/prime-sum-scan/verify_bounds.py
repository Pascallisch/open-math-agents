"""Verify the global prime and pair-product endpoints in both scan programs."""
from math import isqrt, prod

M = 815634435
S = 2*M-6


def deficient(bases):
    return S*prod(p+1 for p in bases) <= 2*M*prod(bases)


def verify():
    # The first two possible outer primes are M-4 and M+26.
    x0, y0 = M-4, M+26
    assert all(any(candidate%p==0 for p in range(3, isqrt(candidate)+1, 2))
               for candidate in range(x0+2, y0, 2))
    x = 864422823
    assert deficient([x, x+2, 2*x-5, M+2*x-2, M+2*x])
    y = 917238238
    a = x0+y
    assert deficient([x0,y,a-7,M+a-4,M+a-2])
    a = 1729262353  # a=x+y+k
    x = (M+a)//3+1
    assert deficient([x,a+1-x,a-2,M+a+1,M+a+3])
    last_a = max(q for q in range(a-36,a) if (M+q)%36 in (6,30))
    assert last_a == 1729262343 and last_a+5 <= 1729262352

    # Given minimum w0 and R=wt, the maximum last-two contribution is
    # (w0+1)(R/w0+1). The coefficient below is positive.
    z0 = x0+y0-7
    w0 = M+x0+y0-4
    v0 = M*x0*y0*z0
    sigma0 = S*(x0+1)*(y0+1)*(z0+1)
    denominator = 2*v0*w0-sigma0*(w0+1)
    assert denominator > 0
    result = (sigma0*w0*(w0+1)-1)//denominator
    assert result == 11974668710057569169 < 2**64
    # The fixed factor S has no prime divisor as large as y or z.
    assert S == 2**12 * 3**2 * 17 * 19 * 137
    print('First prime <= 864422822, second prime <= 917238237, sum <=',last_a+5)
    print('Product of last two primes <=',result)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions for this verifier')
    verify()
