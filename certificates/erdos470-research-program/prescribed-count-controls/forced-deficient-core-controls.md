# Strictly primitive semiperfect completions of a prescribed deficient core

The director's generalization of `semiperfect-prime-progression.md` is valid, subject to the same dense-shell theorem and standard prime number theorem for fixed arithmetic progressions used there. Let h be any odd deficient positive integer, let L≥1, let c be a unit modulo L, and fix any prime floor. Then there are odd strictly primitive semiperfect N=hQ of arbitrarily high rank, with every prime of Q fresh, to exponent one, above the floor and every prime of h, and congruent to c modulo L. The new supports can be made disjoint across successive examples. The actual excess is positive and depends on the construction; no fixed-excess equality is claimed.

Split the permitted class into two reduced progressions modulo Lℓ for an auxiliary odd prime ℓ∤L. Multiply h by successive primes from the first progression above X until its index first reaches at least 2. This happens by divergence of reciprocal primes in a fixed progression. If p is the crossing prime, δ=log(I(hQ₀)/2) satisfies 0≤δ<log(1+1/p). Equality δ=0 must be allowed here: unlike in the fully squarefree construction, h may have arbitrary exponents.

As X grows, p>2X eventually: the reciprocal prime sum in [X,2X] tends to zero, while the fixed crossing distance log(2/I(h)) is positive. A second-progression prime p′∈[3p/4,4p/5] exists by the fixed-progression prime number theorem. When δ<1/(10p), replace p by p′; otherwise leave it. Exactly as in the prior note, this gives

    1/(10p) ≤ log(I(N)/2) < log(1+1/p).

Thus N is abundant and deletion of any fresh prime makes it deficient, since every fresh prime is ≤p. For each old prime r|h, the fixed logarithmic decrement log(I(h)/I(h/r)) is strictly positive. Once X is large enough the upper bound log(1+1/p) is smaller than all these decrements, so deleting any old prime also makes N deficient. This handles arbitrary old exponents. If h=1 there are no old deletions to check. All proper divisors are therefore deficient.

For semiperfection use the same dense dyadic shell H of fresh primes as in the earlier note and put A=N/H. The first progression supplies sufficiently many selected primes in a fixed dyadic shell near p; deleting or replacing the crossing prime changes this by at most one. The dense-shell theorem supplies a proper-divisor subset-sum interval [g,s(H)−g], with g polynomial in p, while H grows exponentially in p. Every prime base dividing A is ≤p, including the fixed old bases of h. Folding the proper H rows over divisors of A therefore yields the interval [g,σ(A)s(H)−g] of proper-divisor sums of N. The lower log-excess bound gives E(N)≥N/(5p)>g. Since A is a proper deficient divisor and H≥g,

    E(N)=σ(A)s(H)−H(2A−σ(A)) ≤ σ(A)s(H)−g.

Thus the true excess is in the represented interval, and complementation proves semiperfection. This uses a proper-row fold, not merely abundance of a divisor; the old core is contained in A rather than in the dense shell.

A finite control with a nonsquare-free forced core is h=9, Q=5·7·11, N=3465. The complete prime deletions have positive deficiencies 6,138,54,6, while its excess 558 has the explicit representation

    558=11(3+5+15)+(5+7+9+15+21+35+45+63+105).

All summands are distinct proper divisors of N. This one example illustrates old-factor primitivity and semiperfection, but does not prove the asymptotic construction. The director proposed the forced-core extension; the shell and folding precedents and their cited dependencies are credited in `semiperfect-prime-progression.md`.
