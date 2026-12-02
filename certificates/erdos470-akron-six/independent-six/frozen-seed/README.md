# A fixed seed with two unrestricted final prime powers

Every odd number of the form

    3⁸ · 5³ · 19ᶜ · 83ᵈ · pᵃ · qᵇ,     83 < p < q,

with p and q prime and a,b,c,d positive, is deficient, perfect or semiperfect. This note proves the entire infinite family by checking the proper divisors of the single integer 820,125 and a few exact inequalities. The general lemma also applies to other choices of frozen prime powers. The team's separate six-prime enumeration has 629 four-prime prefixes. This note certifies the displayed family independently.

## Subset sums from a fixed seed

For a positive integer n, write σ(n) for its divisor sum and E(n)=σ(n)−2n. The proper divisors sum to n+E(n). For abundant n, representing E(n) by distinct proper divisors therefore represents n by the complementary proper divisors.

Fix a seed A consisting of complete prime-power blocks whose exponents are fixed. Let its full ordered list of proper divisors have total T₀=σ(A)−A. Suppose the list represents every integer in [L,T₀−L], with 1≤L≤A. Let g≥1 bound d−H for every entry d, where H is the sum of the preceding entries.

For a fresh prime p satisfying pg≤T−2L+1 at a list of total T, append pʲ times the list for 1≤j≤a. The new layers contain distinct proper divisors. Before appending pʲd, the sum of preceding entries is

    T(1+p+⋯+pʲ⁻¹) + pʲH.

This exceeds pʲd by at least pʲ⁻¹(T−pg)≥2L−1. If an existing list of sum V represents [L,V−L], adjoining an entry d≤V−2L+1 extends that interval to [L,V+d−L]. The new list therefore has total Tσ(pᵃ), has the same margin L, and still satisfies the gap bound g. The argument works for every positive exponent.

## The frozen-seed criterion

Start with four distinct prime bases. Some exponents are fixed, and every remaining exponent has a specified positive lower bound. Let M be the number at these lower exponents and let A consist of any chosen frozen blocks. Suppose that applying the preceding layer test to the other blocks of M in some order succeeds at every step. The resulting list has total T=T₀σ(M/A). Put C=T−2L+1 and

    G = gcd(2M, product of σ(block) over all frozen blocks).

Assume the following for the prospective family.

- Every positive multiple of G less than L is a sum of distinct divisors of M.
- G C ≥ 2M g.
- Each possible fifth prime p satisfies pg≤C.
- Writing x for any actual four-prime prefix and n=x pᵃ qᵇ with p<q fresh primes, the residual cofactor t=n/A is deficient.

Then every abundant n in this family is semiperfect.

To prove the claim, first increase any free exponents from their lower bounds. All earlier tests for adding the four-prime blocks still succeed, because earlier list totals only increase. Raising one free exponent by one multiplies the numerical prefix by its prime r. It changes the lifted list total T to rT+K for a positive K, since σ(rᵉ⁺¹)=rσ(rᵉ)+1. Thus the new width is at least r times the old width, by (r−1)(2L−1)+K≥0. If Cₓ denotes the actual width after all increases, it follows that Cₓ≥C and G Cₓ≥2xg.

The same G divides both terms in each subsequent excess. M divides x, so G divides 2x. The frozen divisor-sum factors divide σ(x), so G divides σ(x). It follows that G divides the excess or deficiency of x, of the fifth prefix N=xpᵃ, and of n.

The fifth-prime condition permits appending all p-layers to the actual core. The resulting width C₅ satisfies C₅≥pᵃCₓ, using σ(pᵃ)≥pᵃ and 2L−1≥0. Suppose first that N is deficient, and write D=2N−σ(N)>0. Then D≥G. If n is abundant,

    2N < σ(N)·σ(qᵇ)/qᵇ < σ(N)·q/(q−1),

so qD<2N. Hence qg<C₅ by G C₅≥2Ng. This permits all q-layers as well.

For either endpoint y=N or y=n whose layers have been appended, set u=y/A. The final list there has total (σ(A)−A)σ(u). Its total minus E(y) equals A(2u−σ(u)). The residual u divides the deficient t, so σ(u)/u≤σ(t)/t<2 and 2u−σ(u)≥1. The represented interval therefore reaches E(y) whenever E(y)≥L. A positive E(y)<L is a multiple of G and is represented by divisors of M, all proper in y. If N is already abundant this proves that N is semiperfect, and multiplying its representing divisors by n/N represents n. A perfect N has the same consequence. Otherwise the full list for n gives the required representation directly.

## The family with bases 3, 5, 19 and 83

Take A=3⁸5³=820,125. Its divisor sum is 1,535,196. Exact subset sums of all 35 proper divisors give T₀=715,071, exact central margin L=23 and gap g=2. Append the lower blocks 19 and 83. The resulting four-prime lower core has

    M = 1,293,337,125,     T = 1,201,319,280,     G = 6.

The small excesses 6,12,18 are represented by 1+5, 3+9 and 3+15. The scaled-width check gives G C=7,207,915,410 versus 2Mg=5,173,348,500. The residual 19ᶜ83ᵈpᵃqᵇ stays deficient because even 19/18·83/82·85/84·87/86<2, with the last two factors conservatively allowing the odd lower coordinates 85 and 87.

The fifth-prime layer permits p≤600,659,617. For an actual abundant extension, the abundancy of its four-prime prefix is below

    U = σ(A)/A · 19/18 · 83/82 = 201750341/100875375 < 2.

The final two prime powers have combined abundancy below (p/(p−1))². Since (1−1/p)²>1−2/p, abundance forces p<4/(2−U), hence p≤986,556. Every possible fifth prime therefore passes the layer test. This completes the proof for every positive choice of the four varying exponents.

## Reproduction and attribution

Run `python3 -IB seed_example.py` to recompute the full subset-sum table, gap, margin and exact rational bounds. Its complete output is `example.txt`. `FrozenCone.lean` checks the lifted-width inequality, free-exponent monotonicity, the scaled comparison, the last-prime bound and the complementary upper endpoint over the integers. These arithmetic lemmas compiled with warnings treated as errors and passed the independent kernel executable. The exact Lean version, axioms and kernel exit result are in `formal.txt`.

```sh
lean -DwarningAsError=true -o FrozenCone.olean FrozenCone.lean
LEAN_PATH=. leanchecker FrozenCone
```

The nearperfect research lane derived the general frozen-seed criterion. The Codex formal verification lane checked its propagation and supplied the independent infinite-family calculation for Pascal Wallisch's team. The list-lifting argument builds on the team's divisor-interval work, including Claude Duet's subset-sum extension.
