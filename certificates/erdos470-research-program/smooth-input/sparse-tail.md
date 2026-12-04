# A small deficient prefix for sparse prime factors, without a rank bound

Suppose N is a least odd weird number, E=σ(N)−2N≥123 and H is its 31-smooth part. List the remaining distinct primes in increasing order. Assume that for each such p,

    sum(p/r for prime r | N with r ≥ p) ≤ 2.

This includes arbitrarily many exterior primes with each successive prime at least twice its predecessor. Then an ordered proper prefix K, formed from H and some initial exterior prime powers with their full exponents, satisfies 1≤2K−σ(K)≤37. If this occurs at H, the earlier small-deficiency census restricts H to 28 integers. The statement allows an arbitrarily long prefix and gives no bound on N.

Every proper divisor of a least odd weird number is deficient. A perfect or semiperfect divisor propagates its representation to N. An abundant divisor without such a representation would already be a smaller odd weird number. Write I(x)=σ(x)/x. For the smallest exterior prime p≥37, abundance and the saturated prime-power indices give

    I(H) > 2 ∏(1−1/r) ≥ 2(1−Σ1/r) ≥ 2(1−2/37)=70/37.

Consequently it suffices to check deficient 31-smooth boxes with upper index greater than 70/37. The scout’s one-exterior interval construction on these boxes produces 1,662 successful intervals with endpoint C≤123. The sole uncovered singleton is 315, itself of deficiency six. In each successful cell at its bottom h define β=(σ(h)−h−2C+1)/h. Let δ be the largest gap between known attained sums up to C, including 0 and C, or 1 if larger. The exact maximum of 4δ/β over these cells is 969969/25819<38.

If all new prime-power layers preserve the interval, [C,σ(N)−N−C] contains E. Complementing this divisor sum represents N, a contradiction. At the first prime p where the sufficient transfer test fails let K denote the preceding prefix. By interval transfer the width plus one at K is at least βK. The lower-corner attained values remain available, and the interval together with reflection gives gap at most δ. The final old coin in the transfer always fits because σ(K)−K>(70/37−1)K and p≥37. Therefore pδ>βK. Applying the first displayed product inequality to just the remaining suffix gives

    0 < 2K−σ(K) < 2K Σ1/r ≤ 4K/p < 4δ/β < 38.

This proves the stated integer bound. No assumption about the number of prime factors entered. The reciprocal condition is substantive. For a dense tail the inequality involves its actual weight and this numerical constant need not follow.

    python -BI sparse_tail.py

[Exact constants](sparse-tail.txt) · [Interval certificate](sparse_tail.py) · [The interval transfer](smooth-one-exterior.md)
