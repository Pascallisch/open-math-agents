# Terminal-square prime roots: local classification and scope

7 December 2026. The director proposed the classification and the 945 control; this is an independent audit. The distinction between congruence solvability and exact excess is essential. The earlier exact deficient-core result is R251, `twohundredfiftyfirst/exact-repeated-terminal.md`.

Fix positive M, b=σ(M), δ=b−2M≠0 and integer k<b. For a fresh prime q, the target congruence at height 2 is

    P(q)=δq²+bq+b−k ≡0 (mod m),
    Δ=b²−4δ(b−k).

The statement “for every positive m there are arbitrarily large prime q with P(q)≡0 mod m” holds if and only if Δ is a nonnegative square and, writing the two rational roots as −v/u and −y/w with primitive integer pairs (u,v), (w,y),

    gcd(|uv|,|wy|)=1.                                         (1)

Repeated roots are allowed. Here the quantifier over q is inside the quantifier over m; no single q is asserted to solve all moduli. The hypothesis k<b rules out a zero root and makes all four displayed integers nonzero.

If Δ is not a nonnegative square, take m=4Δ². Any root q would yield (2δq+b)²≡Δ mod 4Δ². This is impossible. If |Δ| is nonsquare, a prime with odd valuation in Δ gives an odd valuation on one side but an even one on the other at sufficiently high precision. If Δ=−s², reducing modulo 4s² forces s|2δq+b and then a square congruent to −1 modulo 4. Thus a single explicit modulus blocks even integer roots.

If Δ is a square, Gauss's lemma gives P(X)=c(uX+v)(wX+y) with integer c≠0 and both linear factors primitive. If a prime ℓ divides both uv and wy, then for every q with ℓ∤q both linear factors are ℓ-units, so v_ℓ(P(q))=v_ℓ(c). Arbitrarily large primes avoid q=ℓ; modulus ℓ^(v_ℓ(c)+1) is blocked. Conversely, if (1) holds, then for each prime power ℓ^e in m at least one of uv and wy is an ℓ-unit; choose q congruent to that factor's root modulo ℓ^e. Every local residue is a unit. CRT gives a single unit class modulo m, and Dirichlet supplies arbitrarily large primes in it. This covers repeated roots, for which (1) requires |uv|=1.

## Physical local-solvability countercontrol

For the director's M=945, b=1920, δ=30 and k=30,

    P(X)=30(X+1)(X+63).

The root −1 supplies a unit residue modulo every m. For any a≥1 and all sufficiently large primes q≡−1 mod m, with q∤945, the actual N=945q^(2a) is abundant and its actual excess is congruent to 30 modulo m. But that excess is strictly larger than 30, because the already abundant M is a proper divisor and

    E(N)=30q^(2a)+1920(q^(2a−1)+⋯+1)>30.

Thus local solvability does not yield exact target equality or a primitive input. At k=2, the very same M has P(X)≡1 mod 3, a literal small blocking modulus.

## The abundant-core k=2 gap

Let M be odd abundant with δ>0, assume δ≠2 and δ²−δ+1<2M, and put x=2M−δ. The correct completion is

    Δ=x²+4δ(2−δ).                                             (2)

If δ≥3, the hypothesis says x−1>δ(δ−2), so (x−2)²<Δ<x²; in particular x>4. If δ=1 then Δ=x²+4, strictly between x² and (x+2)². In either case Δ≡x² mod 4, and the only possible intermediate square has opposite parity. Hence Δ is nonsquare, and m=4Δ² blocks every integer q. The condition δ≠2 cannot be removed by this argument: if δ=2, Δ=x² and P(X)=(X+1)(2X+b−2), so q≡−1 is a unit root for every modulus. This is a conditional arithmetic statement; no actual odd excess-two M is asserted.

Correction of an earlier oral claim: omitting the term −4δ² from (2) incorrectly suggested that δ=2 could also be excluded. The displayed completion and the director's objection supersede that claim.

For an abundant core, even without the discriminant argument, exact target k=2 is impossible for fresh q≥3 because E(Mq²)>E(M)q²≥q²>2. The new conclusion is stronger in a different direction: under the additional gap hypothesis and δ≠2, a single finite modulus prevents even congruence approximation at height two. It says nothing about allowing a different modulus-dependent core or arbitrary other heights.

R251 uses the opposite sign convention d=2M−σ(M)>0 for deficient cores and proves exact repeated-completion constraints, including q+1≤d+k and 2M≤d(d+k−1)+1. Those are exact-equality bounds and apply to arbitrary terminal heights. The local-root classification above instead concerns every-modulus congruence at height two; the abundant-core application is outside R251's d>0 hypothesis. Neither result subsumes the other.
