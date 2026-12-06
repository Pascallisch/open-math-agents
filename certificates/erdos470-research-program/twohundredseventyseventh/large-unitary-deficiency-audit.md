# Audit: strictly primitive controls with large unitary deficiencies

Fix positive integers D,K. The proposed construction is valid, conditional on the finite-difference prime-choice and dense-shell/cofactor-fold lemmas in `literature/rough-primitive-squares.md`. It gives semiperfect controls, not odd weird numbers or excess-two examples.

Choose a prime ℓ≡1 (mod 3), coprime to 3K, with ℓ>D²+2D+4, and a nontrivial cube root ζ modulo ℓ. Choose a fixed prime P>D+1 with

    P≡−1 (mod lcm(3,K,ℓ)).

The tail progression

    p≡−1 (mod lcm(3,K)),     p≡ζ (mod ℓ)

is a single reduced CRT class. All choices can be taken beyond P+1. The fixed-modulus prime theorem and the same finite-difference proof therefore apply to this progression at exponent 2; their constants may depend on D,K,P,ℓ.

## Cardinality and first crossing

Include P at exponent one and tail bases at exponent two. The finite-difference tier-j alternatives contain the same number 2^{j−1} of tail primes in both alternatives. Reserve up to two additional fixed primes near R and include the required number of them to set the eventual tail count r≡0 (mod 3). Group every otherwise individually optional prime into disjoint triples. These changes preserve the tuning proof: discarding at most two residual primes loses O(1/R) in total weight, triple increments are only a fixed factor larger, and the lower-tier weight ranges still overlap. The order-one tier still contributes Ω(R/log R) selected bases in a fixed dyadic shell.

Taking R→∞, choose the far-scale interval parameters so its progression-prime total weight exceeds the fixed target log(2/I(P)); this is possible because the modulus is fixed. The existing e=2 tuning then selects N with

    1/(4R²) < log(I(N)/2) < 1/(2R²).

Deleting one occurrence of any tail prime p≤R loses more than 1/(2R²) in log index; deleting P loses the fixed positive amount log I(P). Thus every prime-direction predecessor, and hence every proper divisor, is deficient. N is strictly primitive abundant.

The selected order-one shell supplies the cited proper-divisor center and the cofactor fold, unchanged by the cardinality modifications. Its lower endpoint g is polynomial in R whereas E>N/(2R²) and log N=Ω(R); the fold's upper endpoint contains E. Hence E is represented and N is semiperfect. In particular E→∞, so the congruence E≡2 below does not mean E=2.

## Coprimality and excess congruences

All bases are 2 modulo 3. Every prime factor of p²+p+1 is 1 modulo 3 for a tail base p: 3 does not divide that factor, and any other divisor has multiplicative order 3. Therefore no selected base divides a tail Euler factor. A tail base is >P+1, so it cannot divide σ(P)=P+1, and P does not divide its own Euler factor. Thus gcd(N,σ(N))=1.

Modulo K, P≡−1 and all p²≡1; modulo ℓ, P≡−1 and ∏p²≡ζ^{2r}=1. Hence N≡−1 modulo Kℓ. Since P+1 is divisible by Kℓ, σ(N)≡0 there and

    E=σ(N)−2N≡2 (mod Kℓ).

## Every proper nontrivial unitary deficiency exceeds D

Any proper unitary divisor U is P alone, or contains t≥1 complete tail square blocks, with P either absent or present. For P alone, 2P−σ(P)=P−1>D. In every other case σ(U)≡0 (mod ℓ): a tail Euler factor is 0 modulo ℓ, and P+1 is also 0 if P is included. Thus, for ε∈{0,1},

    2U−σ(U) ≡ 2(−1)^ε ζ^{2t} (mod ℓ).

If t≡0 (mod 3), the residue is ±2. For ε=0, U is an odd square, so its deficiency is odd and cannot be 2; for ε=1, the least positive representative of −2 is ℓ−2>D. If t is nonzero mod 3, any positive deficiency d≤D would make ℓ divide one of d²−2d+4 and d²+2d+4, both positive and <ℓ, impossible. All proper divisors are deficient by the first-crossing proof, so every nontrivial proper unitary deficiency is indeed >D.

The shell size gives unbounded rank, and R can be chosen arbitrarily large for each fixed D,K. This is an explicit obstruction to forcing a bounded-deficiency proper unitary core in this family; it does not address nonunitary proper divisors or disprove an overlap conjecture.

## Stronger all-proper-divisor and polylog barrier

The cubic modulus and tail-cardinality congruence are unnecessary for this strengthening. Fix h=lcm(3,K), choose a fixed prime P≡−1 (mod h) with P>D+1, and take all tail primes ≡−1 (mod h) at the same even exponent e=2. The cited finite-difference construction gives

    1/(4R²)<log(I(N)/2)<1/(2R²),

with all tail bases in [R^γ,R], an order-one dyadic reserve of Ω(R/log R) bases, and actual semiperfection by the same center/cofactor fold. It also gives E≡2 (mod K) and gcd(N,σ(N))=1 as before. The two tail-count residue repairs in the preceding cubic construction are not needed here.

Every one-occurrence tail deletion loses

    log(I(p²)/I(p))=log(1+1/[p(p+1)])
       >1/(p²+p+1)>2/(3R²)

for odd p≥3. Deleting P loses a fixed positive amount, which is still larger for large R. Hence every proper divisor U has log(I(U)/2)<−1/(6R²), and for sufficiently large R,

    d(U)=2U−σ(U) ≥ U/(6R²).                               (3)

For any fixed 0<α<1, (3) implies d(U)≥U^α/6 when U≥R^{2/(1−α)}. Below that threshold, at most 2/[(1−α)γ] tail bases can occur in U, even if their exponents are arbitrary up to 2; their index contribution tends uniformly to 1. Since I(P)≤6/5, eventually I(U)≤3/2 and d(U)≥U/2≥U^α/6. Thus **all** proper divisors obey the power bound, including nonunitary ones. For nontrivial U, choosing P>D+1 and then R sufficiently large also gives d(U)>D.

For a stronger polylog statement, choose a small fixed c>0, e.g. c=1/20. If log U≤cγ R^γ log R, then U has at most cR^γ tail bases. Their total log-index contribution is at most 2c for large R, so I(U)≤(6/5)e^{2c}<3/2 and d(U)≥U/2. Otherwise R^γ≪_γ log(2U), and (3) implies

    d(U) ≫_γ U/(log(2U))^{2/γ}

uniformly for every proper U, after adjusting the constant for bounded U. The finite-difference progression parameters can use β=1/2 and γ=2^{−φ(h)−2}, so γ depends only on the fixed progression. This is an obstruction to universal bounded- or small-relative-deficiency extraction from first abundance plus finitely many excess congruences; it does not address exact E=2 or weirdness.

## Any fixed 3-power height

For any fixed j≥1, the same construction works at e=3^j−1, with the fixed e-tier finite-difference argument and precision R^{−e}. The one-occurrence deletion loss is

    log(I(p^e)/I(p^{e−1})) > 1/[p^e I(p^e)]
       > (1−1/p)/p^e > 2/(3R^e)

for sufficiently large R, since all tail bases tend to infinity. Consequently every proper U satisfies d(U)≥U/(6R^e). The same small-U split yields the power bound for any fixed α<1, and the logarithmic split gives

    d(U) ≫_{e,h} U/(log(2U))^{e/γ}.

For p≡2 (mod 3), 3∤σ(p^e). Any other prime divisor either divides e+1=3^j in the p≡1 case, or sees p of nontrivial 3-power order and is 1 modulo 3. Thus no selected 2-mod-3 base divides a tail Euler factor; the tail bases are also >P+1, giving gcd(N,σ(N))=1. The even exponent keeps N≡−1 (mod K), and σ(N) is 0 mod K through P+1, so E≡2 (mod K).

Finally the order-one reserve has Ω_{e,h}(R/log R) bases near R, while Chebyshev's prime bound controls all selected bases. Hence log N=Θ_{e,h}(R), and the tuned logarithmic surplus gives E/N=Θ_{e,h}((log N)^{−e}). Here e is fixed before taking R→∞; no stretched-exponential rate is asserted. The cubic residue/unitary certificate above can be retained as an independent optional refinement, but is not needed for the all-proper-divisor bound.
