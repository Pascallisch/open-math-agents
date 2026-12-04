"""Independent finite sieve for all seven-prime squarefree tails on the 315 kernel."""
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def solve(shift):
    six = (631,641,643,647,653,659)
    a = 104*prod(p+1 for p in six)
    b = 105*prod(six)
    assert a < b
    # All six-base prefixes have index at most the first six. Adding the last
    # base must cross the target index, so q < a/(b-a).
    last = (a-1)//(b-a)
    primes = [p for p in range(631,last+1) if prime(p)]
    assert tuple(primes[:6]) == six
    solutions, leaf_prefixes = [], 0

    def inspect(chosen, start, a, b, left):
        nonlocal leaf_prefixes
        if left == 1:
            leaf_prefixes += 1
            assert a < b
            q, rem = divmod(a-shift,b-a)
            if not rem and q > chosen[-1] and q <= last and prime(q):
                sol = chosen + (q,)
                assert 104*prod(p+1 for p in sol) == 105*prod(sol)+shift
                solutions.append(sol)
            return
        # Products of the smallest consecutive remaining choices bound all continuations.
        for index in range(start,len(primes)-left+1):
            block=primes[index:index+left]
            if a*prod(p+1 for p in block) <= b*prod(block):
                break
            p=block[0]
            inspect(chosen+(p,),index+1,a*(p+1),b*p,left-1)

    inspect((),0,104,105,7)
    return last,leaf_prefixes,solutions


if __name__ == "__main__":
    fixed=(631,641,643,647,653,659,3541)
    planted=104*prod(p+1 for p in fixed)-105*prod(fixed)
    for shift in (105,planted):
        last,count,sol=solve(shift)
        assert (not sol) if shift==105 else (fixed in sol)
        print("shift",shift,"last-prime upper bound",last,"six-prime prefixes",count,"solutions",sol)
