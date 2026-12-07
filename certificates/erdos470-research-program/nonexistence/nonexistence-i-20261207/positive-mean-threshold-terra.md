# Positive mean-deficit threshold: a partial reconstruction

7 December 2026. Retain exactly the hypotheses and notation of the director's `centered-excess.md`, including the same actual excess E, and write η=E/(2N), H=κ(C)Δ/2. No normalized coverage, bounded rank, bounded spread or restriction to singletons is needed for the following algebraic consequence of the director's majorization inequality:

    (1 + 1/S)(1 + η) ≥ (1 + 1/Y) exp(H).                    (1)

Indeed I(T)=(1+1/S)(1+η), while the cited majorization proves log I(T)≥log(1+1/Y)+H. Hence W=(1+1/S)(1+η)exp(-H) must exceed 1, and

    Y ≥ 1/(W−1).                                             (2)

For Y>S this gives the exact necessary condition

    H ≤ log(1+η) + log(1+(Y−S)/(Y(S+1))).                   (3)

In particular, an entire family with positive mean deficit is excluded whenever the reverse strict inequality holds. A weaker explicit necessary condition is

    Y−S ≥ S(S+1)[H−log(1+η)],                               (4)

where the right side may be negative. The exact logarithmic criterion (3) is sharper than replacing exponentials by their linear lower bounds; it does not by itself solve the unrestricted positive-deficit region. It is a repackaging and slight strengthening of the director's comparison, not an independent solution to the odd weird problem. The strong-convexity input and effective bases are credited as in that source.

First arithmetic compatibility in the specified normalized three-singleton case: D|K with K odd makes A=K/D odd and S=2A−1≡1 (mod 4). For p₁<p₂<p₃, all greater than 3, Y=(p₁+p₂+p₃−3)/9. Thus 9(Y−S) is an odd integer; if Y>S, its least possible value is 1. In this first lattice layer, p₁+p₂+p₃=9S+4, and the smallest possible variance excess is Δ=50/3. Equality requires consecutive prime gaps 4,2, which uniquely give the formal triple (3S−2,3S+2,3S+4). These are all 1,2,1 mod 3, satisfying the mixed-residue condition. At S=5 the formal triple (13,17,19) illustrates the lattice arithmetic only; no core, abundance, coverage, actual miss or weirdness is asserted. In particular it is not a compatible example of the full theorem.

Proof of the Δ assertion: with gaps 2a,2b (a,b≥1), the pairwise variance identity yields Δ=[(4a²−1)+(4b²−1)+(4(a+b)²−4)]/3. The formal minimum a=b=1 is impossible for primes >3, since one of three numbers with gaps 2,2 is divisible by 3. The next minimum is (a,b)=(1,2) or (2,1), giving 50/3. The first gives total 3p₁+8, incompatible with 9S+4 mod 3, and the second gives p₁=3S−2.

At this first layer the necessary inequality (3) becomes

    log(1+η) + log(1+1/[9Y(S+1)]) ≥ κ(C)Δ/2 ≥ 25κ(C)/3.

This supplies an infinite-family exclusion whenever the left side is strictly smaller than 25κ(C)/3, with no assumption of the minimal-gap shape. For S→∞ with primes pᵢ∼3S and η≥0, the lattice term is order S⁻² whereas κ(C)Δ is order S⁻³ for bounded Δ, so this estimate alone does not exclude the first layer. Larger spread may strengthen Δ; actual realizability remains open. This derivation is self-checked only; the prerequisites and external graph/supplier claims need independent review.

## Consequence at the first positive layer under the mixed actual-excess scale

Suppose in addition that S→∞, pᵢ∼3S, and e=E/D=O(S), as in the quoted mixed sublinear missed-excess theorem. At Y−S=1/9, η=e/((S+1)T)=O(S⁻³), and κ(C)=(2+o(1))/(27S³). Therefore (3) forces

    Δ ≤ (3+o(1))S,    (p₃−p₁)² ≤ (6+o(1))S.             (5)

For the second bound, the pairwise identity gives Δ=[(p₂−p₁)²+(p₃−p₂)²+(p₃−p₁)²−6]/3≥(p₃−p₁)²/2−2. Thus the entire infinite family in this first positive lattice layer with liminf (p₃−p₁)²/S>6 is excluded at the same actual E. This recovers the known first-variance-width constant from the general effective-mean comparison; it is not claimed as a new independent theorem. The endpoint and widths below it remain compatible with this inequality. The argument does not assume that the formal minimum-variance triple is realized.

More precisely, if g₁=p₂−p₁ and g₂=p₃−p₂, then Δ=w²/2+(g₁−g₂)²/6−2. Hence on the surviving endpoint w²/S→6, (5) also forces g₁−g₂=o(√S). This is a necessary endpoint shape and does not assert that such a prime triple or core exists.
