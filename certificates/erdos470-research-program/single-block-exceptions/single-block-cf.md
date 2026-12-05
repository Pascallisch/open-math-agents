# Exact continued fractions for a single prime-power core

Let N be any odd strictly primitive abundant integer, with actual excess E>0. Take two distinct prime blocks p^a∥N and q^b∥N, put y=N/(p^a q^b), and write σ(y)/y=u/v in lowest terms. Set

    α = 2p^a/σ(p^a).

If p is the least prime factor of N, then, at **every** rank and positive excess,

    q < 2αv².                                                         (1)

The director's argument checks; the explicit Euclidean formulas and sharpened exceptional branch below are an independent audit. If p^a is a singleton, (1) holds for **any** p, whether or not it is the least base.

## The exact Euclidean expansion

For a=1 the canonical continued fraction for α=2p/(p+1) is [1;2] at p=3 and [1;1,(p−1)/2] at p≥5. Its only proper lower convergent is 1.

For a≥2 put R=p+p²+⋯+p^(a−1). At p≥5 the expansion is

    [1;1,(p−3)/2,1,1,R/2]              when a is odd,
    [1;1,(p−3)/2,1,1,(R−1)/2,2]        when a is even.

At p=3 replace the initial [1;1,0,1,1] by [1;2,1], retaining the same final suffix. Indeed the lower convergent after that common prefix is 2(p−1)/p, its preceding convergent is p/((p+1)/2), and the exact next complete quotient is R/2. The formulas also hold at a=2, where a terminal partial quotient may equal one before the final 2.

Consequently the **only** proper lower convergents are

    1,   (p−2)/((p−1)/2),   2(p−1)/p,                                (2)

with duplicates removed; at p=3 the first two coincide. These are actual convergents, not all semiconvergents.

## Excluding the large-q branch

The prior [fixed-core reduction](reduced-denominator-cf.md) gives 0<α−u/v<α/q, because p^a y=N/q^b is deficient. If q≥2αv², Legendre's theorem makes u/v a proper lower convergent of α.

The value 1 forces y=1, since every integer y>1 has σ(y)>y. Then N has only two odd prime bases and is deficient by the saturated bound (3/2)(5/4)=15/8<2. The denominator p in the third convergent cannot divide y because y is coprime to p. In the middle convergent v=(p−1)/2 divides y. It is even and therefore impossible when p≡1 mod4. If p is the least base and v>1, any prime factor of v would be a prime factor of y smaller than p, also impossible. At p=3 the value v=1 is the already excluded y=1 case. Thus no large-q branch exists for least p, proving (1). For a=1 there is only the first convergent, giving the stronger singleton statement for arbitrary p.

## Sharpening the arbitrary-p escape

If p is not required to be least, a≥2 and the middle convergent survives, then p≡3 mod4 and

    v=(p−1)/2,    σ(y)/y=(2v−1)/v.

Let g=gcd(y,σ(y)). Since y is a unitary divisor of N, g|E. The displayed identity gives

    y=gv is an odd square,   2y−σ(y)=g,   sf(v)=sf(g)|E.              (3)

The square assertion uses that g and the convergent numerator are odd, so σ(y) is odd. Thus a fixed excess permits only squarefree kernels sf((p−1)/2) drawn from its divisors. In particular, if E is a power of two then g=1 and any escape needs an **odd almost-perfect square** y>1, with p=2y+1≡3 mod8. This is a conditional reduction, not an assertion that such y or N exists. At arbitrary E, neither (3) nor the bound (1) is a global rank cutoff.

`python -BI check-single-block-cf.py` tests the exact patterns and lower-convergent lists for 288 prime/exponent pairs and checks (1), including the arbitrary-singleton strengthening, on seven genuine primitive abundant controls. The symbolic Euclidean derivation establishes the unbounded result; the finite tests do not replace it. [Receipt](single-block-cf-check.txt)
