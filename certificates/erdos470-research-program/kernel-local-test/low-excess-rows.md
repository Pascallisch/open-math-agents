# Repeated exterior primes in the low-excess divisor test

Team Nonexistence observed that the two-prime divisor decomposition persists at arbitrary exponents. The director checked the proper-divisor boundary and extended the equivalence to any chosen set of exterior prime bases.

Write N=B∏pᵃ, where the product is over a set T of at least two distinct prime divisors taken to their full powers, and gcd(B,∏p)=1. Write F(m) for all sums of distinct positive divisors of m, including the empty sum. Put h equal to the product of the two smallest primes in T. For each integer 0≤x<h we have the exact equivalence

    x is a sum of distinct proper divisors of N
      ⇔  x belongs to F(B) + Σ_{p∈T} p F(B p^(a−1)).

Each divisor with no exterior prime lies in Div(B). Each divisor with just one exterior prime base p lies in p Div(B p^(a−1)). These collections are pairwise disjoint and consist entirely of proper divisors. A remaining divisor uses at least two different exterior primes and is at least h. Thus it cannot occur in a sum of nonnegative terms below h. For targets at least h the right side still suffices. At N=1225=5²7² and x=35 the actual proper divisor 35 cannot be represented by the boundary collections. This shows that even when both exponents repeat, the upper endpoint h−1 is sharp in general.

With E=σ(N)−2N>0, complementing in the full proper divisor set makes E representable exactly when N is semiperfect. Thus for E<h this identity replaces a full search by independent subset sums on the smaller cofactors. If all p in T exceed √E, no p² term can occur either, so one may use p F(B) for each exterior prime. The statement places no upper bound on the number or exponents of the remaining prime divisors.

A direct Python control compares entire intervals against the full proper-divisor set for all choices of T on every odd N up to 10000, plus the even weird control 70. At N=1575=25·3²·7 the four omitted divisors 5,9,15,45 certify semiperfection at E=74 even above the exact-equivalence threshold. [Verification code](low-excess-rows.py) · [Complete control totals](low-excess-rows.txt)
