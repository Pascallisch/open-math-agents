# Independent check of the square-terminal E=4 inverse

Terra Nonexistence I, 7 December 2026. This audits Team Existence's `existence/e942-20261207/terra-e4-square-terminal.md`, including the exact controls; that note credits the prior E=4 order and dominant-square work. It is not a complete E=4 search. Independent external review remains outstanding.

Let H=z² be odd and 3-free, S=σ(H), D=2H−S>0, and let t be a fresh prime. S and D are odd. Multiplicativity and the same actual excess give

    E(Ht)=S−Dt=4  iff  D(t+1)=2(H−2).

Because D is odd, this is equivalent to D|(H−2) and t=2(H−2)/D−1. Both numerator H−2 and D are odd, hence the quotient is odd and t≡1 mod4. Thus a prime t is automatically odd and is not 3: under these hypotheses the note's additional 3∤t condition is redundant. This does not remove the requirements that the computed t be positive, prime, and fresh. H=1 gives t=−3 and is not a solution.

The resulting N=Ht is odd, 3-free and has actual E=4. Any distinct proper divisors are odd, so a sum of them equal to 4 must be either the single divisor 4 or 1+3; neither is available. Thus N is weird by the exact excess-complement criterion. The converse applies only to a factorization in this specified square-prefix, fresh singleton-prime lane.

Since H≡1 mod3 and t≠3, if t≡2 mod3 then 3 divides S(t+1)=σ(N), whereas 2N+4≡2 mod3. Hence t≡1 mod3, so t≡1 mod12. Now σ(N)≡2N+4≡0 mod3 and t+1≡2 mod3 imply 3|S and D≡2 mod3. For every block ℓ^e||H, e is even. If ℓ≡2 mod3, σ(ℓ^e)≡1 mod3; if ℓ≡1 mod3, it is e+1 mod3. Thus at least one base ℓ≡1 mod3 has e≡2 mod6.

For every prime ℓ|D, D|(z²−2) gives z²≡2 modℓ. Such an odd ℓ cannot divide z, so the exact quadratic character condition is (2/ℓ)=1, equivalent to ℓ≡1 or7 mod8. Since D≡2 mod3, at least one ℓ≡2 mod3 occurs in D at odd valuation; CRT yields ℓ≡17 or23 mod24. In fact the entire D is 17 or23 mod24: its prime factors are all ±1 mod8, so D≡1 or7 mod8, and D≡2 mod3. Also gcd(H,D)=1 from D|(H−2) and odd D, so gcd(H,S)=1; t|S−4 makes gcd(t,S)=1 because t is odd.

The author's `terra-e4-square-terminal.py` passes for the two stated six-base squares, verifying their true defects and the bad-character prime factors. This is an exact control for those two inputs, not a search over square cores and not a verification of any solution. Higher odd terminal heights, prefixes divisible by 3, and all other E=4 configurations remain outside this lane.
