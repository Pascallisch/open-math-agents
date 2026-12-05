# Fixed-character sieve for a varying high-gap excess

Let X be any fixed odd deficient positive integer and N=XU, gcd(X,U)=1, with E=σ(N)−2N>0 and q=P⁻(U)>E. Write N=Kz² with K squarefree, and d=sf(2EK). The director's fixed-character extension of the earlier finite-order sieve is valid under the stated fixed-menu hypotheses; no strict-primitivity assumption is needed.

If an odd prime ℓ divides σ(U) but does not divide 2X, then ℓ divides neither E nor N. Indeed, ℓ|E would imply ℓ|2N, and then ℓ|U because ℓ∤2X; this contradicts ℓ≤E<q. Since ℓ|σ(N)=2N+E and ℓ∤E, also ℓ∤N. Reducing the equation modulo ℓ gives

    (−2EK/ℓ)=1, equivalently (−d/ℓ)=1.

Thus for fixed d, every odd output prime of σ(U) outside the fixed finite set dividing 2X·disc(Q(√−d)) is non-inert in one fixed imaginary quadratic field, even as E varies. Once q>d, no tail base can occur to an odd exponent: any such base divides K, is coprime to 2E, and would therefore divide d despite being >d. Hence U is square.

Suppose every tail exponent a has a+1 divisible by some element of a fixed finite set V of odd primes. For each r^a||U choose v∈V with v|a+1; Φ_v(r) divides σ(U). The existing dimension-3/2 sieve discussed in `exponent-stripping.md` applies uniformly in E to each fixed v, provided the quadratic character is not the exceptional quadratic character of Q(ζ_v), equivalently |disc(Q(√−d))|≠v. Ignoring the finitely many primes dividing 2X or the fixed discriminant changes no convergence. The finite union of allowed input primes then has convergent reciprocal sum. Its tail is arbitrarily small, so for the fixed deficient X, sufficiently large q makes I(U)<2/I(X), contradicting abundance. The threshold may depend on X,d,V; it is not a uniform bound over varying d or an unbounded index menu.

For X=40005, the high-gap equations give E=6m, 13∤m and m≡3U mod13. If U is square and m₀=sf(m), then K=sf(X)=4445 and

    d=sf(13335m₀),       (m₀/13)=1,

because 3 is a square mod13. An exceptional prime v can occur only when v≡3 mod4 and d=v, i.e. m₀=sf(13335v). Since 13335 is a quadratic residue mod13, the m₀ condition further requires v≠13 and (v/13)=1. The exception is not vacuous: v=3 corresponds to m₀=4445, which is a square modulo 13. Fixing m₀ and a finite successor-prime menu therefore excludes sufficiently distant square-tail completions unless the menu contains this compatible exceptional conductor. Unbounded successor prime indices, varying m₀, and the exceptional conductor remain open.

The director proposed the variable-excess extension; the fixed-menu sieve and its literature dependencies are credited in `exponent-stripping.md`. This note checks uniformity and records the exceptional-conductor scope; it does not claim an unrestricted solution.

## Pure exceptional successor powers are impossible

The director found a stronger elementary restriction in the 40005 high-gap slice. Put A=13335 and B=13312, so A is squarefree and gcd(A,B)=1. If the exceptional conductor is an odd prime v, then d=sf(A m₀)=v forces m₀=sf(Av). In particular

    C=A/gcd(A,v) | m,  and therefore  C | σ(U),

using Bσ(U)−AU=m. Since q>v, all tail bases are distinct from v, and U is square.

If v≠3 then 3|C. But if every tail exponent successor is a pure power v^b, no tail block's divisor sum is divisible by 3: for a base 1 mod3 its odd successor length is nonzero mod3, while for a base −1 mod3 the odd alternating sum is 1. If v=3 then 5|C, but no such block contributes a factor 5: for a base 1 mod5 its successor length 3^b is a 5-unit, while all other base orders mod5 are 2 or 4 and cannot divide odd 3^b. Thus **every pure exceptional-v tail is excluded**, including the previously compatible v=23.

The argument gives necessary mixed-order information too. For v≠3, v is also not 5 (a prime negative-discriminant conductor is 3 mod4), so 15|C. Since all tail successor lengths are odd, 3|σ(U) forces a successor divisible by 3, and 5|σ(U) forces one divisible by 5, possibly on the same base. For v=3, a successor divisible by 5 is forced. A chosen finite menu that covers each successor need not itself list these extra divisors, since a block can have more than one successor-prime divisor. These restrictions do not control the reciprocal mass of exceptional-v blocks and do not settle the mixed case.
