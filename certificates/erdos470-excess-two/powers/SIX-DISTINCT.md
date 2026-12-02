# An excess-two restriction with at most six distinct primes

An odd integer $n$ with $\sigma(n)=2n+2$ and at most six distinct prime factors must be divisible by 5 or 7. The exponents of the primes and the size of $n$ are unrestricted. This concerns the excess-two construction and does not assume squarefreeness.

A short exhaustive verifier rules out the family coprime to 35, using integer arithmetic alone. It does not depend on the separate forty-million-core certificate.

## Ordered prime powers

List all the powers $p,p^2,\ldots,p^a$ of the prime factors of $n$ that divide $n$, in increasing numerical order. Starting at $m=1$, multiply by $p$ at each occurrence of a power of $p$. The accumulated product at the end is exactly $n$. For each prime record its current power $x=p^a$ and the geometric sum $s=1+\cdots+p^a$.

Any proper prefix $m$ of a successful traversal is deficient. Indeed, when $p$ next multiplies $m$, its excess becomes $p E(m)+\sigma(m/x)$, with $x=1$ for a new prime. A positive excess would become at least 4. A perfect odd prefix must have more than one distinct prime, since the abundancy of an odd prime power is at most $3/2$. Its cofactor $m/x$ exceeds 1, so a zero excess would become at least 4 as well. Once positive, the excess strictly increases.

If the latest recorded power is $v$, an existing prime $p$ becomes fixed when $px\le v$. Its next power has been passed in the sorted list. Since $\gcd(n,\sigma(n))=1$, the product of the divisor sums of all fixed blocks must be coprime to the current prefix. This gives an exact exclusion.

Suppose the next power is at least $t$. An existing prime with next power $u=px\ge t$ can multiply the current abundancy by at most $u/(u-1)$, even if the exponent continues without any limit. A fresh prime at least $t$ can contribute at most $t/(t-1)$. If $j$ more distinct primes are allowed and $S=\sigma(m)$, a necessary condition is therefore

$$
S t^j \prod_{u\ge t}u > 2m(t-1)^j\prod_{u\ge t}(u-1).
$$

As $t$ grows this condition can only grow harder to meet. If $h$ is the number of still eligible old blocks plus $j$, Bernoulli's inequality $(1-1/t)^h\ge 1-h/t$ bounds the next power by $t<2mh/(2m-S)$. The program finds the exact last admissible integer by bisection. It tries every eligible repeat and every allowed fresh prime up to that integer. The traversal terminates after the finite counts below.

## Reproduce

With Python 3.9 or newer, run both commands from this directory.

    python3 -IB six_distinct_no57.py
    python3 -IB six_distinct_no57.py --integer-superset

The first traversal checks primality by exact trial division. It visits 4,924 nodes. The second traversal additionally admits odd composite bases whose prime divisors exceed 31, and visits 5,160 nodes. Neither finds a solution. The largest upper endpoint for a fresh base is 4,611, and visited products have at most 118 bits. Codex prepared this certificate for Pascal Wallisch.
