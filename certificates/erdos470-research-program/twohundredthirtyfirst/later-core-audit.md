# Audit: fixed-modulus obstruction for bounded later-core rank

Fix an odd deficient H and nonnegative integers k,R,B. Choose M satisfying

    M>2^k σ(H)+1,       M>(R+1)B+1.

The claims below are valid with the explicitly stated bounded-core or bounded-row scope. They do not imply that any constructed number is weird.

## Strict first crossings

The primes in the reduced residue class 1 modulo M have divergent reciprocal sum. Choose a starting point beyond every prime factor of H and so large that the smallest max(n₀,1) allowed factors cannot reach index 2, and that

    1+1/p < c=min_{r|H prime} I(H)/I(H/r)

for every remaining p. Here I(x)=σ(x)/x, and c>1 because the index increases strictly when an existing prime-power exponent is raised. If H=1, there are no old prime directions and any convenient c>1 can be used. The divergent reciprocal sum makes the product of (1+1/p) unbounded, so the first nondeficient prefix N=H∏p_i exists; by construction it has more than n₀ fresh singleton factors and at least two. As 4|σ(N) but v₂(2N)=1, this prefix cannot be perfect and is abundant.

Removing a fresh prime leaves index at most that obtained by deleting the largest fresh prime, which is the deficient preceding prefix. For an old prime r|H, the first-crossing bound gives I(N)<2(1+1/p_last)<2c, hence I(N/r)<2. Monotonicity of I under divisibility then makes every proper divisor deficient. Starting sufficiently far out also ensures the number of fresh primes is as large as prescribed. The prime number theorem in this fixed arithmetic progression implies successive eligible primes have ratio tending to 1, so the optional adjacent-ratio bound <2 can be imposed by starting later.

## Later cores using at most k fresh primes

For any h|H and any t≤k selected exterior primes, let C=h∏_{i=1}^t p_i. Every divisor of C has an old part d|h and its residue modulo M is d. Summing the old parts over all proper divisors of C gives exactly

    L=2^t σ(h)−h ≤2^k σ(H)−1 < M−1.

Therefore all proper-divisor subset sums of C have residues among 0,1,…,L. A consecutive integer interval of such sums has length at most L+1: it cannot cross the forbidden residue L+1. If [g,s(C)−g] is a proper-sum center, its length is s(C)−2g+1, so necessarily

    g ≥ (s(C)−L)/2.

This applies to any selection of at most k exterior bases, not only a prefix. It does not rule out a center after incorporating an unbounded number of exterior bases.

## Fixed-cardinality and bounded-row seeds

For the fixed old core, normalized variables z,x∈[0,B], an anchor exterior prime p, and any fixed-cardinality sum of k' exterior prime coins,

    z+px+Σq_i ≡ z+x+k'  (mod M).

All residues lie in an arc of length 2B+1, so no certified consecutive interval can be longer. A fixed auxiliary sum F only translates this arc.

Likewise, for at most R selected scaled interval rows in addition to the unscaled row, with all their exterior multipliers congruent to 1 modulo M, every normalized sum lies in the residue arc [0,(R+1)B], translated by fixed F. Because this arc is shorter than M, every actual consecutive interval has length at most (R+1)B+1. This applies to exact target or weighted analysis of those same bounded rows as well as sufficient interval criteria. Additional freely varying bare-prime cardinality, rows whose multipliers have a nontrivial old factor modulo M, and unbounded-rank repaired lattices are outside this bound.

The construction defeats neither semiperfection nor all possible changing-core seeds. It is a genuine obstruction to forcing a wide center or wide interval from a uniformly bounded number of the specified old-core/exterior rows.
