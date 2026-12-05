# Fixed odd exact excess: a growing-menu mass obstruction beyond any fixed core

This synthesizes the growing-successor sieve (director and earlier independent audits), Team Nonexistence's averaged restart count for the empty-core height theorem, and the exact low-excess output audit. Its basic fixed-order estimate is the general odd-excess version of a classical argument in [Yamada, Theorem 1.4 and §5](https://arxiv.org/pdf/1609.08795#page=14); it is not claimed as new. The added conclusions below use the averaged menu estimate at **every** prime scale and an arbitrary fixed deficient unitary core.

## 1. Fixed exact target, arbitrary prime span

Fix a nonzero odd integer `E` and `η>0`. For sufficiently large p put

    fη(p) = √log p /(loglog p)^(1/2+η).

Consider all possible pairs `(p,a)` where `p^a∥N` in any odd `N` with `σ(N)=2N+E`. Call p screened if at least one allowed exponent a at p satisfies `P⁻(a+1)≤fη(p)`. Then the entire union of screened primes is reciprocal-convergent, with tail

    Σ_(p≥Q screened) 1/(p−1) ≪_(E,η) (loglog Q)^(−η).

Indeed `σ(N)` odd implies N square. For every odd output prime b∤2E, the identity gives `4N≡−2E (mod b)` with N a nonzero square. The character `χ` of `Q(√−2E)` is therefore +1 at b. This is true for outputs at every scale, including b greater than the least input; only finitely many primes dividing 2E need be discarded. The conductor is divisible by 8 because E is odd. Chinese remainder independence at 2 gives exactly half inert classes over `b≡1 (mod ℓ)` for every odd prime ℓ, including divisors of the odd conductor part. Whenever `ℓ|a+1` the factor `Φℓ(p)` divides `σ(p^a)`. Thus inert b≡1 mod ℓ forbid the ℓ−1 nonzero roots in the prime-base sieve.

Here is the precise transfer from the [averaged restart bound](../uniform-sieve-and-joint-fold/prior-odd-excess-height.md), formulas (1)–(3). On `[X,2X)`, its sieve estimates depend on the exponent only by `ℓ|a+1, ℓ≤L`, not by a itself. Take `3≤L≤(log X)^2`, cutoff product level `z=X^(1/4)`, `y=z^c`, and sums over inert b in `(W,y]`. There is no longer a need for the earlier assumption that y be less than the overall least input prime: the fixed E observation supplies the exact same forbidden roots on the whole range, except at the fixed finite exempt set. Increase `C_D` in `W₀=max(C_D,L³)` to exceed those exemptions. The summed Bombieri–Vinogradov error, first-good restart costs and sieve denominator are otherwise identical. This proves the bound `O_E((L/√log(2L)) X/(log X)^(3/2))` for the union of the eligible bases in every such shell. Choose `L` comparable to `fη(2X)` (monotone eventually), obtaining

    O_(E,η)(X/[log X (loglog X)^(1+η)]).

Summing its reciprocals over `[2^j,2^(j+1))` gives the stated bound by the convergence of `Σ1/[j(log j)^(1+η)]`. This proof does not assume a relation between X and the eventual maximum prime, input rank, or N.

## 2. Consequence for a fixed deficient core

Suppose now `E>0`, `N=ZB`, `gcd(Z,B)=1`, `Z` fixed deficient, and `q=P⁻(B)`. Write `γ=2/I(Z)>1`. Positivity gives `log I(B)>log γ`. Every block whose actual successor has `P⁻(a+1)≤fη(p)` belongs to the screened prime set, and its log abundancy is at most `log(p/(p−1))≤1/(p−1)`. Therefore blocks outside the menu must account for at least

    log γ − O_(E,η)((loglog q)^(−η))

of **actual log abundancy**, not just a count of prime factors. In particular no sufficiently rough completion of a fixed deficient Z can use only the screened menu, at any rank, exponent multiplicity or prime span. There is no explicit numerical cutoff here. This statement applies only to fixed positive odd actual excess; it does not use the paired-offset interval or impose a high-gap premise. For varying E the fixed-character **and** finite-exemption constants in this proof must not be treated as uniform.

## 3. Height scale attached to that core

The same shell count gives, for every fixed deficient unitary Z and positive odd E, in any such solution with large q,

    log B ≫_(E,Z) q^γ √(log q · loglog q),   γ = 2/I(Z).

Here is the transfer. Since `log I(B)≤Σ1/(p−1)`, we have `Σ_(p|B)1/p≥(1−1/q)log γ`. Put `X₀=e^(−4) q^γ`. The sum of reciprocal primes in `[q,X₀)` equals `log γ−(4/γ+o(1))/log q` by quantitative Mertens (the usual fixed-modulus prime number theorem is ample). Thus at least `1/log q` of actual reciprocal mass is at `p≥X₀`, for q large since γ≤2. On `[X₀2^j, X₀2^(j+1))` put threshold `A_j=A·2^(−j/2)`, where `A=κ√(log q loglog q)` and κ>0 is sufficiently small. A prime with exponent `a<A_j` has a successor prime `ℓ≤A_j+1`; there are no such blocks once `A_j≤2`. The uniform averaged sieve therefore gives total low-exponent reciprocal mass

    ≪_E (log q)^(−3/2) Σ_(j:A_j>2) A_j/√log(2A_j)
    ≪_E (log q)^(−3/2) A/√log(2A) < 1/(2log q).

The geometric sum is bounded by splitting at `A_j=√A`. The only shells used for this computation have log X comparable to log q. Every other block with `p≥X₀` has `a≥A·2^(−j/2)` and so `a p log p≥A X₀ log X₀`. Multiplying by 1/p over their reciprocal mass yields the stated lower bound on `Σ a log p=log B`. The same fixed-seed height mechanism was already noted by Team Nonexistence in `inert-successor-uniformity.md`, under fixed class, finite deficiency and seed-erasure hypotheses. The present exact odd-E specialization makes the erasures independent of the core and is paired with the new arbitrary-span reciprocal tail. This height bound is not a claim of impossibility. Team Nonexistence independently verified the averaged transfer and exponent, and the literature scout checked the literature antecedent and removal of the high-gap premise.

## 4. Why the modular square control does not contradict the sieve

The companion control matches E=5 to arbitrary depth at 2,3,5,7,13,2801 and has abundant clean outputs. Its actual E differs at 11. The global sieve tests inert **prime divisors** of every cyclotomic output, not just the residues of its product. Thus the control neither satisfies this stronger sieve nor challenges its tail-mass conclusion. For Z=21609, any **actual** E=5 completion with all fresh primes above 7 would be an odd weird witness: the only possible coins at target 5 are 1 and 3, and neither together nor apart gives 5. For this shape, the theorem excludes sufficiently rough tails made entirely of prime squares; it leaves large successor exponents and the remaining bounded-lowest-prime families. It does not settle the original question.

A separate bounded check in that same E=5 lane uses the stronger per-output filter directly. If `3|a+1`, any such tail prime p>7 must be 2 mod3, must avoid 2 and 4 mod7, and every prime factor of `p²+p+1` must have `(-10/r)=+1`: sigma is nonzero modulo 3 and 7 in the exact equation, and 5 never divides the cyclotomic output. Through 100000 there are exactly 881 prime bases satisfying these necessary conditions. Even their saturated product `∏p/(p−1)` is below `1136/1000 < 43218/36413`, so they cannot fill the core's deficiency at any exponents with `3|a+1`. Independent exact programs use trial division and SymPy factorization respectively. This closes a bounded-prime-span case and says nothing by itself about supports spanning both inside and outside that range. [Trial division](e5-order3-prefix.py) · [Independent factorization](e5-order3-prefix-independent.py)
