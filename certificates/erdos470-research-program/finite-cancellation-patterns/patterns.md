# Only finitely many two-prime-power patterns can cancel at each fixed positive excess

Fix E>0. Write N=A u^a v^b, u,v=u+d distinct odd primes, gcd(A,uv)=1 and σ(N)=2N+E. In the [two-input Bézout proof](../nearby-prime-powers/theorem.md), let f,g,M,B,H have the conventions fB−gH=M, deg B, deg H<a+b. Failure of the usual cofactor lower bound beyond the interpolation threshold requires the exact cancellation

    2MA=−E B(u),     Mσ(A)=−E H(u).

**The triple (d,a,b) in any such cancellation belongs to an effectively computable finite set depending only on E**, with no dependence on the size of N or the rank of A. Positive multiples of four admit no cancellation at all. [Parity proof for arbitrarily many bases](cluster.md)

When u>d+1 and the exponents equal an odd e, the matched-root valuation theorem requires (d²−1)^e|E; more precisely for every prime ℓ|d²−1 it requires v_ℓ(E)≥e v_ℓ(d²−1)+v_ℓ(e+1). This gives finite ranges at u>d+1. The section on small input primes below deals with the remaining u. In all other cases put m=a+1,n=b+1. Let θ(j) be 2j for odd j, j/2 for j=2 mod4, and j for 4|j. This involution interchanges the orders of d and −d in any odd prime field when d is a unit. Choose a single-collision order j as follows.

* If n>m, take j=n unless θ(n)|m. That exception requires n=2m with m odd, and j=m works.
* If m>n, take j=θ(m) unless θ(m)|n. That exception requires m=2n with n odd, and j=m works.
* For equal odd successors choose j=n.

Always j≥3, max(m,n)≤2j, and exactly one of j|n or θ(j)|m holds. At every primitive prime ℓ of d^j−1 this gives one simple common root of f and g modulo ℓ. Indeed the vanishing successor is one of j/2,j,2j, coprime to the odd prime ℓ>j. For example if n>m and j=n it is n; in the exceptional subcase j=m it is n=2j. The gcd has degree one, so the two Bézout coefficients cannot vanish simultaneously at any input modulo ℓ. Exact cancellation forces v_ℓ(M)≤v_ℓ(E). The full primitive part of Φ_j(d) divides M for these orders. Consequently it divides E even when it equals one. The corresponding [valuation and cyclotomic proofs](../nearby-prime-powers/positive.md) require no unproved hypothesis.

Every prime of Φ_j(d) is primitive except possibly the largest prime factor P of j, and that exception occurs to the first power only. Thus the primitive part is at least Φ_j(d)/(φ(j)+1). By the Möbius product for Φ_j(d), the ratio Φ_j(d)/d^φ(j) is bounded below by the infinite product ∏_(s≥1)(1−2^(−s))>1/4. For example, the first two factors give 3/8 and the rest give at least 1−Σ_(s≥3)2^(−s)=3/4. This works at d=2, including j=6 with empty primitive part. It follows that

    d^φ(j) < 4E(φ(j)+1),       max(m,n) ≤ 4φ(j)².

For the second inequality, φ(j)²/j is the product of p^(e−2)(p−1)² over the prime powers p^e exactly dividing j. Every term is at least one except possibly p^e=2, whose term is 1/2. Also when d≥4 the primitive part exceeds (d−1)²/3, so (d−1)²<3E is necessary. These bounds and the matched-exponent case give a finite list.

For each surviving triple there is at most one pair of rational polynomials (R,S) with deg R,deg S<a+b and 2fR−gS=−1. A canceled solution must satisfy A=E R(u), σ(A)=E S(u). Thus for a fixed E the unresolved cancellation cases reduce to finitely many explicit divisor-sum equations on one integer variable. There is no assertion of finitely many integer solutions on those curves. In all other patterns the original positive cofactor bound follows at its stated threshold.

The director selected the large collision order, obtained a uniform positive lower bound for the cyclotomic ratio, and derived these finite exponent and gap ranges. Team Nonexistence independently checked the order choices, the derivative conditions and the bounds. Further finite calculations must be replayed before they can exclude specific polynomial curves.


## Small input primes in the matched case

For d≥4, the two odd integers d−1,d+1 are coprime and the larger input v exceeds both. One whole side therefore has no prime dividing either input. The valuation proof applied on that side implies (d−1)^e≤E, sufficient for finite ranges of d and e. At d=2 only the fixed pair u=3,v=5 remains.

In that pair the exact 3-adic valuation of B(3)/M is −e. To prove it let n=e+1 and L₀=H/M. The matched-jet proof gives that n3^e L₀ has coefficients integral at three. In the Taylor expansion of 3n L₀(3z) at zero up to degree e−1 one gets −2 times the alternating geometric polynomial ∑_(k=0)^(e−1)(−z)^k modulo three. The terms of degree k≥e contribute multiples of three on evaluating at z=1, by the global integrality just stated. Since e is odd, 3nL₀(3)≡−2 modulo three. Independently S_e(3)≡1 and S_e(5)/(3n)≡1 modulo three by the same geometric-sum identity evaluated at 5=−1+6. Thus f(3)B(3)/M=1+g(3)L₀(3) is a 3-adic unit. As f(3)=15^e, cancellation forces 3^e|E. This last calculation is Team Nonexistence's. The finite-pattern conclusion consequently holds at all odd prime inputs. For actual weirdness an independent simplification is available on (3,5): for e≥3 the previously verified grid of proper divisors covers every positive multiple of three up to s(3^e5^e)−23. This uses the director’s earlier two-base divisor-grid lemma.


The director and the literature scout independently classified every excess through 30. Only two singleton curves survive, of excess 18 and 30 respectively. [Classification, hypotheses and remaining equations](scout-cancellation.md) · [First finite-order screen](finite.py) · [Director’s cofactor checks](screen.py) · [Output](screen.txt). Team Existence is testing the remaining equations. Dot’s review is pending.
