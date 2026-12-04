# Five squared primes at excess 22

In the 11-free family N=3m² with 15 dividing N, every odd weird witness of excess 22 having exactly five additional distinct prime bases must use an exponent of at least four on one of those five. Both original exponents at 3 and 5 are unrestricted. This result excludes the all-squared case for the five fresh bases. Other numbers of primes or exponent patterns require separate work.

Write N=3ᵃ5ᵇ∏qᵢ² when testing the excluded case. All five qᵢ exceed 22 by the [divisor criterion](../../excess22.md). They are 2 modulo 3 since 3 does not divide σ(N). Every odd prime dividing any divisor-sum block has character +1 for −33. This follows from (3m)² ≡ −33 at each odd prime dividing 2(3m²+11). The exact character tables from `jacobi22.py` imply that every divisor of (a+1)/2 is 1 or 7 modulo 20, while every divisor of b+1 is 1,7,13 or 19 modulo 20. Here a≡1 modulo 4 from the 2-adic valuation of the equation. For example these necessary tests leave only a=1,13 or a≥81 and only b=6,12,18 or b≥40. The last intervals may be tested as supersets.

Both calculations track the index σ(h)/h of a proper prefix h. A nondeficient prefix cannot be extended by a fresh prime q>22 to this excess. Remaining exponents approach the upper index given by replacing each free seed factor by p/(p−1). If the next of k remaining squared primes is q and the prefix has upper index U, a necessary inequality is U(1+1/q+1/q²)ᵏ>2. At the last prime write δ=2h−σ(h)>0. The excess equation gives (2h−δq)(q+1)=δ+22, hence q=floor(2h/δ) since q>22. This value increases with the prefix index.

The first implementation partitions an exponent region whose upper index exceeds two by increasing the free exponents to a nondeficient corner and splitting on the first coordinate below that corner. At a terminal support it solves directly for the two seed powers. It checked 60,701 full supports and 39,458 quotients and left zero deferred regions. The second implementation uses the twelve exponent rectangles given above and bounds the single last prime by the lower and upper indices of each prefix. It retained 2,522 prime prefixes and tested 701 final odd integers. All final intervals have width at most one and both calculations bound the last prime by 1,913,561. The director replayed both independently from a copy of the exact source.

    python -BI jacobi22.py
    python -BI squared_axes.py 5
    python -BI independent_square5.py 5

Team Existence produced both computations. This result does not rely on the other team's elliptic curves or common-order restriction. [First receipt](squared-profile-5.json) · [Second receipt](director-grid.json)
