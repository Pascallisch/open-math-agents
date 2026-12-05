# General fixed cyclotomic-index sieve audit

In the exact unique-kernel setting, let a fixed finite set W of distinct integers w>1 divide m=a+1. The input-prime sieve exponent is

    κ = 1 + (#{even w∈W} + #{odd w∈W : 8633∤w})/2.

For p outside finitely many primes, roots of Φ_w modulo p are exactly units of order w, giving φ(w) distinct roots; distinct w give disjoint classes. If w is odd, these roots are squares. The quadratic character (8633/p) is nontrivial on p≡1 modw unless both 89 and 97 divide w, so its inert restriction has average half or zero respectively.

If w=2^j u with j≥1 and u odd, a root r of exact order w has

    (r/p) = (−1)^((p−1)/w) = (−1)^((p−1)/2^j).

On p≡1 modw, the bit at 2^{j+1} is free and independent of the odd conductor 8633, even when 8633|u. Therefore exactly half the progression classes give (8633r/p)=−1. Every even w contributes 1/2. The residue 0 contributes 1. In particular 12|m allows W={2,3,4,6,12}, with κ=7/2. These are fixed-index estimates; κ and implied constants are not uniform when W varies.

The self-contained Selberg calculation in hundredfiftythird/low-successor-sieve.md checks: with g(p)=ρ(p)/p and h(p)=g(p)/(1−g(p)), the identity 1/g(gcd(d,e))=Σ_{k|gcd(d,e)}1/h(k) gives the stated diagonal quadratic form. Finite Möbius inversion gives λ1=1 and |λ_d|≤h(d)/g(d); bounded ρ(p) gives the d^ε error estimates. Fixed-modulus prime progression estimates supply both Σg(p)=κ loglog z+O(1) and Σ_{p≤y}g(p)log p=O(log y), the latter needed for the Markov step. Thus the fixed-dimensional bound follows, after omitting finitely many small p and restoring input primes below the sieve cutoff.
