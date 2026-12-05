# Height at a fixed odd squarefree excess kernel

Fix a positive odd squarefree E₀. There are c(E₀)>0 and r₀(E₀) such that every odd positive integer N satisfying

    σ(N)=2N+E₀s²,    r=P⁻(N)≥r₀

with s odd satisfies

    log N ≥ c(E₀) r² √(log r · loglog r).

No assumption is made about the exponent or prime rank of N, about its largest prime, about (s,N), or about any representation of its excess. In particular every fixed positive odd excess is included. By contrast even excess does not force N to be square and this argument alone supplies no analogous conclusion there.

**Inputs and attribution.** The literature scout identified Yamada's direct fixed exponent-order least-prime theorem, and noted that primes b<r permit any square multiplier s of the fixed excess kernel. Earlier Team Existence used a fixed-order dimension-3/2 sieve at even excess 22 with a prescribed input kernel, using an elementary additive large sieve proof. Here we average the order prime uniformly and use both the harmonic mass and exponent height on moving intervals. Standard analytic inputs are the Bombieri–Vinogradov theorem in its prime-count/maximal-residue form, Brun–Titchmarsh, and quantitative Mertens from the prime number theorem (error o(1/log r) for the moving interval in the last step). No unproved prime-pair conjecture or assumed uniformity in the fixed-order sieve constants enters. [Yamada, Theorem 1.4 and section 5](https://arxiv.org/pdf/1609.08795#page=14) · [Earlier elementary large-sieve inequality](../existence/reciprocal-sieve.md)

### A uniform growing menu of exponent orders

Since σ(N) is odd, N=x². All its positive exponents are even. Let χ be the primitive quadratic character of the field Q(√(−2E₀)), of conductor D divisible by 8. An unramified χ-inert prime b<r cannot divide σ(N): the congruence 2x²≡−E₀s² mod b would force b|x,s, contradicting b<r. If ℓ|e+1, ℓ odd prime, for an input q^e, the polynomial Φℓ(q) divides σ(q^e). Hence whenever b<r is inert and b≡1 mod ℓ, the ℓ−1 unit residues of order ℓ modulo b are forbidden for q.

For X comparable to r² up to a polylogarithmic factor, fix z=X^(1/4), y=z^c, with a small absolute c>0. Then y<r. For 3≤L≤(log X)², the number of primes in [X,2X] which occur with some even e<L in any admissible N of least prime ≥r is

    ≪_D  [L/√log(2L)] X/(log X)^(3/2).                       (1)

Indeed the odd integer e+1 has a prime factor ℓ≤L+1; enlarging L by 1 is harmless. For each ℓ select a cutoff W between W₀=max(C_D,L³) and y. Only inert b in (W,y] contribute extra excluded classes; all primes b≤y exclude zero since q is prime and q≥X. Let

    H_ℓ(W,y) = (ℓ−1) Σ_{W<b≤y, b prime, b≡1 mod ℓ, χ(b)=−1} 1/b.

For ℓ≤L the given joint conditions select 1/[2(ℓ−1)] of the invertible classes mod lcm(D,ℓ), and this is a union of at most φ(D) classes. The 2-part of the quadratic character is nontrivial and independent of the odd congruence, including at ℓ|D. Distinct ℓ outside D give distinct moduli Dℓ. The finite exceptions ℓ|D may be summed with multiplicity bounded in terms of D. The Bombieri–Vinogradov theorem and partial summation therefore give, for any fixed K and W₀≤W<y,

    Σ_{ℓ≤L, prime odd} |H_ℓ(W,y) − (1/2)log(log y/log W)|
         ≪_{D,K} L/(log W)^(K−1).                              (2)

To check uniformity, for t≥W≥L³ the moduli Dℓ lie below t^(1/2)/(log t)^B for all large L, with B required by BV for the chosen K. Its total error in the unweighted prime counts, summed over relevant moduli and maximal classes, is O_{D,K}(t/log^K t). Multiplication by ℓ−1 costs at most L. Partial summation including both endpoints proves (2); bounded small L are covered by increasing C_D, with K fixed once (e.g. K=5). The linear reference integral is exact since the prime main term is li(t).

For the moment use an arbitrary W with H_ℓ(W,y)≥(1/2)log(log y/log W)−1. The additive sieve of denominator z bounds the number for that ℓ by

    ≪_D X √log W / (log X)^(3/2).                              (3)

For completeness take ν_b=ℓ for the extra primes b and ν_b=1 otherwise, up to y, and multiplicative weights g(b)=ν_b/(b−ν_b). The additive large-sieve upper estimate is O(X+z²)/Σ_{d≤z} μ²(d)g(d) for these supported squarefree d. Under the full product weighting, inclusion probability of b equals ν_b/b. The expected log d is O(log y) uniformly in ℓ: the basic primes give O(log y); at b≡1 mod ℓ with b>W≥L³, Brun–Titchmarsh yields O(t/((ℓ−1)log t)) counting primes up to t≥W. Partial summation bounds the additional expectation (ℓ−1)Σ log b/b by O(log y). With fixed small c, Markov retains at least half the product at d≤z. By Mertens the full product is ≫log y·exp(H_ℓ), since the logarithmic gain per extra prime is at least (ν_b−1)/b. This gives (3) with constants uniform in ℓ,W. The support cutoff y<r, rather than all b≤z, ensures the claim survives a square scale s that shares primes with N.

For each ℓ choose the first good cutoff in W₀,W₁,… where log W_(j+1)=2 log W_j until reaching y (include y as the final cutoff). At y the inequality defining a good cutoff holds automatically. By (2), at most O(L/(log W_j)^(K−1)) order primes fail at any j. Summing their first costs gives

    Σ_{ℓ≤L} √log W(ℓ)
      ≪ π(L)√log W₀ + L Σ_{j≥0} √(2 log W_j)/(log W_j)^(K−1)
      ≪_D L / √log(2L).

For the last step use π(L)≪L/log(2L), W₀=max(C_D,L³), and K=5. Thus summing (3) proves (1), including small L by a constant adjustment. A proof with uniform Siegel–Walfisz instead gives a slightly weaker family of bounds with any power strictly below 1/2.

### Translating the prime count into height

Put a=exp(−4), X₀=a r². From I(N)>2,

    Σ_{q|N}1/q > (1−1/r)log 2.

All primes r≤q<X₀ have reciprocal sum log(log X₀/log r)+o(1/log r)=log2−(2+o(1))/log r. The quantitative prime number theorem at r and X₀ gives the stated error. Thus the actual inputs q≥X₀ contribute at least 1/log r for all sufficiently large r, with room to spare.

Choose L=c₀√(log r loglog r), with a sufficiently small fixed positive c₀ depending only on E₀. In the j-th dyadic shell q∈[X₀2^j,2X₀2^j), count as low those e=v_q(N)<L_j=L 2^(−j/2). There are no low primes once L_j≤2. Thus every relevant X=X₀2^j lies below X₀L², where (1) is uniform, and log X is comparable to log r. Applying (1) in each shell and dividing by X shows that the total reciprocal weight of low inputs is

    ≪_D  (log r)^(−3/2) Σ_{j:L_j>2} L_j/√log(2L_j)
      ≪_D  L / [√log(2L) (log r)^(3/2)]  <  1/(2log r).

For the geometric sum bound, split at L_j=√L. Above it the denominator is ≫√log L and the sum of the numerators is O(L); below it the sum is O(√L). Rounding the few L_j between 2 and 3 costs an absolute amount. The final strict inequality follows by choosing c₀ small before taking r large. This shell-dependent threshold avoids losing a factor loglog r from the count of dyadic shells.

Each remaining high input in this range or above it satisfies e q log q≥a L r² log(ar²), since e≥L2^(−j/2) and q≥a r²2^j. Consequently its reciprocal is at most e log q/[a L r² log(ar²)]. Their total reciprocal weight is ≥1/(2log r), so summing e log q≤log N gives log N≫a L r², as claimed. The threshold and constants have not been numerically optimized.

## Uniformity in a growing kernel and density among all small odd excesses

For any fixed A,ε>0, when E₀≤(log r)^A the weaker exponent form log N ≫_{A,ε} r²(log r)^(1/2−ε) is uniform over those squarefree kernels. In the local sieve choose W=exp((log r)^δ) with δ small in terms of ε. Every modulus lcm(D,ℓ) lies below a fixed power of log W for ℓ≤√log r. Siegel–Walfisz, summing the O(D) classes and multiplying by ℓ, gives H_ℓ(W,y)≥(1/2)log(log y/log W)−O(1) uniformly: choose its error log power greater than (A+3)/δ+2. Formula (3) with this W costs at most (log r)^(δ/2). Union over all ℓ≤L_j and the high-exponent calculation, now with L=(log r)^(1/2−ε), give the stated bound. At E₀≤(loglog r)^A the full square-root factor is uniform: for L_j≥√L use the earlier BV average with the extra factor O(D log(2D)) for the number of classes and any repeated moduli ℓ|D. This factor is a fixed power of log L_j and is absorbed by increasing K. For L_j<√L apply the same union estimate at √L uniformly and multiply by the O(log L) such shells, still negligible versus L/√log L. The constants may depend on A.

A different uniform statement concerns the whole empty-core odd-excess range. For each R sufficiently large and A>0, there is a set of at most O_A(R/(log R)^A) exceptional positive integers E≤2R such that every *odd* E outside it, and every odd N with σ(N)=2N+E and R≤r=P⁻(N)≤2R, satisfies

    log N ≫_A R²√(log R loglog R).

For this proof use a common upper sieve-prime endpoint y=R^c for sufficiently small fixed c (e.g. first take c<1/16 and reduce for the Brun–Titchmarsh expectation). The input base windows are between aR² and O(R²log R loglog R); fixed y therefore still gives (3). Put W₀=(log R)^(A+10), followed by the earlier doubling-log restart cutoffs as far as y. For b<r the polynomial-order classes are forbidden whenever the Legendre symbol (−2E/b) is −1 **or zero**. The latter follows since b|E then gives σ(N)≡2N≠0 mod b. Thus use

    1_{forbidden b} ≥ (1−(−2E/b))/2.

For each order prime ℓ≤2√(log R loglog R) and cutoff W≥W₀ consider the character sum C_E=(ℓ−1) Σ_{W<b≤y, b≡1 modℓ} (−2E/b)/b. Averaging its squared absolute value over 1≤E≤2R gives

    mean |C_E|² ≪ ℓ²(1/W+y²/R).

For the diagonal use Σ_{b>W}1/b²≤1/(W−1). Every off-diagonal Legendre product is a nonprincipal character mod bb′, whose complete-period sum is zero and whose incomplete remainder costs at most bb′. Summing after division by bb′ costs at most y²/R. Thus all order primes and all O(log R) cutoffs simultaneously satisfy |C_E|≤1 outside a set of size O_A(R/log^A R), by Markov and union bounds. This upper bound also covers restricting to odd E. No restriction on the squarefree part of such E is used.

For the remaining deterministic prime-progression mass, use (2) with no discriminant modulus or inertness condition and density 1/(ℓ−1); then halve its main term. When applying this good-start argument in each input shell, the common W₀ has log W₀≍_A loglog R. The sum of first costs is O_A(π(L_j)√loglog R+L_j/(loglog R)^2). On shells with L_j≥√L this is O_A(L_j/√log L_j), since log L_j≍loglog R. The tail L_j<√L is bounded at order cap √L by the same estimate multiplied by O(log L) and is negligible. This yields the same low-exponent reciprocal bound as before. The normality estimate is uniform in R≤r≤2R and all N, since only R enters the exceptional set, and the PNT/height step can use the actual r. The claim describes a height obstruction for almost all odd E, without asserting absence of solutions of greater height.

[Finite local checks](odd_excess_local_controls.py) include an exact limit to the small inert-prime assertion. At N=495²=245025 the excess is 8833=73·11², and 11 is inert for −146 and divides σ(N). It also divides N and exceeds the least input 3, as the proof permits. [Receipt](odd-excess-local-controls.txt)

## Exceptional conductors and the even empty-core case

These estimates are staged for independent review. Fix A,ε>0 and R≤r≤2R. Among all positive odd squarefree E₀≤R^A, except for O_{A,ε}(R^ε) exceptional kernels, the full height estimate above holds with constant depending only on A,ε, simultaneously over every square scale. For odd actual excesses E≤2R the square scales of the exceptional kernels account for O_{ε}(R^(1/2+ε)) possibilities. Under GRH for Dirichlet characters there are no exceptional kernels.

Moreover, for even E=2c<r write N=u x² and c=c₀s², with u,c₀ squarefree. Suppose u≤R^A. Except for at most O_{A,ε}(R^ε) ordered pairs (u,c₀), the same bound log N≫_{A,ε}R²√(log R loglog R) holds at every choice of s and every prime span. This includes fixed E=2 with all but the stated number of moderate u. The case u=1 cannot arise, since σ of an odd square is odd. Again under GRH the exceptional set is empty.

**Density input.** The classical Dirichlet zero-density inequality over primitive characters has the form

    Σ_(q≤Q) Σ_(θ mod q primitive) N(1−δ,T,θ)
        ≪ (Q²T)^(C δ) (log QT)^C

with an absolute C for 0<δ<1/4, and Q,T≥2. A weaker version allowing an arbitrarily small fixed supplementary power also suffices. Fix L=2√(log R loglog R), T=R². For odd excess use the primitive quadratic character χ of Q(√−2E₀). For even, use Q(√−uc₀). Consider every primitive character inducing χψ where ψ runs through all characters modulo the odd primes ℓ≤L or is principal (also require conjugates). Its conductor is at most Q=O_A(R^(A+2)). All such products are nonprincipal: in the odd case χ is ramified at 2, while in the even case at least one odd prime ≥R divides u and does not divide c₀, since c<r/2≤R. Choose a small constant δ depending on A,ε. The number of primitive characters having any zero in Re≥1−δ, |Im|≤T is O_{A,ε}(R^(ε/2)). For any particular bad primitive character θ, fixing ℓ and ψ determines χ uniquely by cancellation in the group of primitive Dirichlet characters (induce from a common modulus). The number of pairs ℓ,ψ is O(L²); conductor 2 exceptions never cost an additional multiplicity. In the even case χ determines the single squarefree product u c₀ and all of its prime factors ≥R are precisely those of u, since every factor of c₀ is <R. Thus each recovered χ determines at most one ordered pair (u,c₀). Absorb the polylogarithmic multiplicity in R^ε. [Classical density estimate discussed in Lemke Oliver–Thorner, introduction](https://rlemke01.math.tufts.edu/papers/15-AutoLFZDE.pdf#page=4)

**Prime tail at good characters.** Put W₀=(log R)^M where M depends on A,ε and is taken large after δ. For W₀≤W≤y=R^c and any good nonprincipal primitive θ as above, the truncated explicit formula and partial summation imply

    | Σ_(W<b≤y, b prime) θ(b)/b | ≪_{A,δ} W^(−δ/2) (log R)^3.

For details evaluate ψ(x,θ) at half-integers. Truncate at a height between T/2 and T away from zeros in the standard explicit formula. All zeros present have Re≤1−δ; by the functional equation applied also to the conjugate, |ρ| is bounded below by δ. Their inverse absolute values sum to O_δ(log²(QT)); this follows from the standard unit-height zero-count bound O(log(Q(|t|+2))). The remainder for x≤R^c≤R is O_A(log² R+x log²(QT)/T) at a half-integer, and moving the endpoint costs O(log x). Possible O(log(QT)/δ) terms from zero ordinate are harmless. Removing powers of primes costs O(√x log²x). With partial summation these estimates give the displayed bound, relaxing δ to δ/2 to absorb logarithms and lower-order terms. Passing to an imprimitive χψ deletes Euler factors at primes of the modulus, a total harmonic cost O(log Q/W); this is again smaller than the bound. Equivalently use a smoothed prime-count explicit formula. Under GRH the same argument works for every primitive twist with fixed δ=1/4.

For odd ℓ≤L, character orthogonality gives a uniform absolute O(1) bound for (ℓ−1)Σχ(b)/b on b≡1 modℓ between W and y: it is the sum of at most ℓ such tails. Choose M to absorb ℓ, (log R)^3 and the conductor deletion terms. Inert and ramified primes below r cannot divide σ(N). Indeed if χ(b)=−1 the quadratic congruence requires b|N; if b is ramified via E₀ or c₀, then σ(N)≡2N≠0 mod b. The remaining conductor prime 2 is omitted throughout. Thus use the lower bound (1−χ(b))/2 for forbidden output primes. The principal progression mass, averaged over the odd ℓ, is the earlier BV estimate at starting W₀: the sum of first restart costs is O_A(π(L_j)√loglog R + L_j/(loglog R)^2) in each shell. This proves the same dimension-3/2 estimate on the aggregate set of bases with even e<L_j. At even E all primes q of odd exponent, whatever its size, also have Φ₂(q)=q+1 in σ(N), so one extra residue is forbidden for every inert b. The same upper sieve for this single order costs O(√loglog R·X/(log R)^(3/2)) per shell. Only O(log L) shells with L_j>1 can have low exponents and the extra total is o(1/log R). For L_j≤1 the high-height inequality counts every positive exponent directly. The preceding harmonic-to-height argument applies unchanged. The theorem makes no claim about kernels above R^A, which may occur for squarefree inputs and other general even-excess numbers.

**Necessary L-value anomaly at nearly minimal height.** For any C and an odd empty-core excess E≤r with log N≤Cr², some odd prime ℓ=O_C(1) and χ=χ_(−2E) (primitive) satisfy, for any fixed sufficiently small positive δ₁ and η=1/log(r^δ₁),

    ∏_(ψ mod ℓ) |L(1+η,χψ)| ≫_C log r.

Indeed take X₀=e^(−4)r². Primes above X₁=C' r² supply at most Cr²/(X₁log X₁), so a sufficiently large C' leaves ≥1/(2log r) on [X₀,X₁]. In a finite number of these dyadic intervals some one has ≫_C X/log X actual input bases. Removing all bases with e≥L' costs at most Cr²/(L' log X) there, which is smaller if L' is a large constant depending on C. Pigeonhole the finitely many primes ℓ|e+1. The upper sieve for this fixed order now forces the forbidden harmonic mass (ℓ−1)Σ_(b≤r^δ₁,b=1 modℓ,χ(b)≠1)1/b to be O_C(1), since its unrestricted cardinality was a positive prime proportion. Changing a sharp endpoint to weight b^(−1−η) costs O(1) for the prime harmonic measure, by the elementary integral after the prime upper bound. Projection with all characters mod ℓ gives the logarithm of the displayed product, up to O_C(1) from higher Euler powers. Its main term is (ℓ−1) times the harmonic mass on b≡1 modℓ, namely loglog r+O_C(1). Finite imprimitive Euler factors can equivalently be retained in χψ. The root conductor defining χ may be taken primitive also when E is not squarefree; exceptional primes in its square part can only remove additional possible residues. GRH's usual small Euler product bound excludes this large product. The previous zero-density argument supplies a quantitatively stronger typical height conclusion. No unconditional global nonexistence result follows from the L-value condition.

Primary inputs confirmed by the literature scout. M. Jutila, “Zero-density estimates for L-functions,” Acta Arith. 32 (1977), p. 56, Corollary (1.6) and its k=2 specialization, bounds the sum over primitive characters of N(α,T) by Oε((Q²T)^(2(1−α)+ε)) for α≥21/26. Pilatte, Proposition 2.9 and Appendix A, gives for a nonprincipal character zero-free on Re(s)>1−δ through height x^δ the uniform prime average O(x^(−δ)log³(qx)), covering imprimitive characters as well. [Jutila p. 56](https://matwbn.icm.edu.pl/ksiazki/aa/aa32/aa3216.pdf#page=2) · [Pilatte Proposition 2.9](https://opencryptology.org/2024/629/versions/20260428T172000Z.pdf#page=10)
