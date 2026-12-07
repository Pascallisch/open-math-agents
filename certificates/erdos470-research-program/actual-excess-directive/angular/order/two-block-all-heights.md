# Effective two-prime completion at a fixed deficient prefix

Let A=104σ(H), B=105H, d=B−A>0, for either certified prefix in the [input and one-block certificates](../../../existence/e942-20261207/terra-e942-terminal-all-heights.md). The ordinary equation for a genuinely fresh prime-power block rᵉ and distinct fresh singleton prime s is

    B rᵉ s − A σ(rᵉ)(s+1) = κ.

The original target uses κ=−157. Positive κ=1 and 19 are intermediate defects on a different construction. Their values do not solve the original problem. Denote U=1+r+⋯+r^(e−1) and x=d rᵉ−AU, the intermediate defect. At the three targets x is positive since xs=Aσ(rᵉ)+κ>0.

## A degree-one remainder at every height

    x(s+1) = B rᵉ+κ,              (r−1)x = (dr−B)rᵉ+A.
    x [B(r−1)−(dr−B)(s+1)] = B(A+κ)−dκr = W(r).

The second line follows by cross multiplication. In particular x divides the linear expression W independently of e; at e=2 this complements Terra Existence's [fixed resultant](../../../existence/e942-20261207/terra-e942-square-singleton-resultant.md). For these six physical parameter choices gcd(d,B(A+κ))=1 and d>1, so W never vanishes. More generally for distinct fresh prime r,s with r coprime to B and x nonzero the same conclusion holds without the gcd calculation. If κ=0 then W=AB. Otherwise W=0 implies (dr−B)κ=BA and B(r−1)=(dr−B)(s+1). Together they give ds=A+κ and κr=Bs, impossible for such r and s. The identity uses the actual singleton divisor sum, so a composite s checked only with output s+1 is not an input.

Put y=⌊A/d⌋+2 and G=dy−B>0. For e≥2 and x>0 the earlier square boundary implies r≥y: at r≤y−1 the normalized square defect is already negative, and the normalized defect decreases with the exponent. For r≥y the second identity gives x>G r^(e−1). Hence

    G r^(e−1) < x ≤ |W(r)| ≤ B|A+κ|+d|κ|r.

At r=y the left side exceeds the last bound for e=6 for the first prefix and e=5 for the second at all three κ. After dividing by r the left side is nondecreasing and the last bound decreases, so all higher exponents are excluded everywhere. Height five always makes 3 divide σ(r⁵) for r≠3. In both prefixes σ(H)≡2 mod3 and any admissible singleton s is 1 mod3. When κ=−157 the full σ-output must be 2 mod3, giving σ(rᵉ)≡2 mod3. Among the surviving heights 1 through 4 this requires e=1 or 4 and r≡1 mod3. At κ=1,19 it instead requires σ(rᵉ)≡1 mod3, leaving e=2,3,4. [Independent proof and local fourth-power control](../../../existence/e942-20261207/terra-e942-two-block-all-height-audit.md)

## Both singleton completions are impossible

This check exhausts all integer bases in the allowed positive-defect range for both prefixes, using no factorization or primality test. At e=1 order r≤s by symmetry and let r₀=⌊A/d⌋+1. Since dr−A>0, one has r≥r₀. The identities are

    (dr−A)(ds−A)=C=AB+dκ,      d r s=A(r+s+1)+κ.
    r+s ≡ −1−κ A⁻¹ (mod d).

For a cutoff R≥r₀, test r₀≤r<R by exact division. For r≥R let x₀=dR−A. Positive factors x=dr−A, C/x=ds−A satisfy x₀≤x≤√C. Since x+C/x decreases to √C, the possible sums t are confined to

    2R ≤ t ≤ ⌊(2A+x₀+⌊C/x₀⌋)/d⌋

and the single residue class above. For each t there is exactly one candidate product v=[A(t+1)+κ]/d; integrality and a nonnegative square discriminant t²−4v of the correct parity recover all candidates. The direct portion uses one division per target for the first prefix and 46,933 for the second; at most 46,935 sum classes remain. Every one of the six searches returns the empty set. For the first prefix even the unsplit range of sums already misses the sole congruence class. The small cutoff changes only run time.

Consequently **for either prefix and any exact completion by rᵉ and s, the exponent must be four and r must be 1 modulo 3.** The actual equation and fresh primality requirements in that last shape are open. The positive defects 1 and 19 still have the separate e=2,3,4 possibilities. The two-fixed-prefix result does not exclude constructions on other prefixes, or with three more primes.

Terra Existence located the square–singleton elimination and two certified physical prefixes. The director proved the degree-one remainder for every exponent, derived the seed-dependent thresholds and the split by the sum of the primes, and exhausted the singleton cases. Terra Existence independently reconstructed the degree-one remainder and cutoffs. Posca's older fixed-pair resultant and Duet's boundary analysis are related earlier work. [Director's certificate](check-two-block-sums.py) · [Exact output](two-block-sums.out)

Terra Existence independently exhausted both singleton cases for each seed at all three shifts using a cutoff of 32,768, a different square-residue sieve and exact discriminants. For the fourth-power case it also derived a unique possible singleton at each admissible first base. [Independent replay and fourth-power bounds](../../../existence/e942-20261207/terra-e942-two-singleton-replay.md)
