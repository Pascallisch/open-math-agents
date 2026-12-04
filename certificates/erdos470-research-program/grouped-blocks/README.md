# Exact coverage by four divisor layers above 1155

Let h = 1155 and let 1 < u < v be odd integers with gcd(uv,h) = 1. The numbers u and v may share factors. Consider the divisors of huv belonging to the four sets d, du, dv, duv, with d running through the positive divisors of h. Delete huv itself. These remaining divisors have a subset summing to huv **if and only if**

    (u−384)(v−384) ≤ 147840.

In particular, any odd number divisible by such a product huv is semiperfect. There is no bound on its other prime factors or their exponents. This also applies when u and v are distinct products or powers that share a prime. The condition uv divides N/h is required.

## Proof

The four sets are pairwise disjoint because their respective parts coprime to h are 1,u,v,uv. Since σ(h) = 2304 and 2h−σ(h) = 6, their proper elements have total at least huv exactly when 6uv ≤ 2304(1+u+v). This is the displayed condition.

Let D be the subset sums of the full set of divisors of h. Enumerating its 16 divisors gives all of [0,2304] except 2, 1147, 1150, 1151, 1152, 1153, 1154, 1157 and 2302. In particular D contains every multiple of 6 through 2304 except 1152.

Take all proper h-divisors on the uv layer, giving (h−6)uv. It remains to find a,b,c in D with av+bu+c = 6uv. When u≤384, a = 6u belongs to D since u is odd. This one choice works for every v.

When u>384, the condition gives (u−384)² < 147840 and v ≤ 384 + floor(147840/(u−384)). The smallest admissible u is 389, so v≤29952. Two independent exact programs exhaust this region. It contains 30,299 pairs, of which 855 share a nontrivial factor. Taking a = 2304 works for 30,294 pairs. The remaining five solutions are below.

| u | v | a | b | c |
|---:|---:|---:|---:|---:|
| 409 | 3149 | 2303 | 1162 | 241 |
| 491 | 883 | 2303 | 1156 | 173 |
| 527 | 709 | 2303 | 1155 | 346 |
| 557 | 619 | 2301 | 1156 | 487 |
| 571 | 587 | 2301 | 1156 | 299 |

The primary program reconstructs and checks an actual sum of distinct proper divisors for every pair. The independent program traverses v first, computes D with bitsets, and finds proper divisors to omit, with no restriction on the coefficient used by the primary program. Both produce the same digest of the covered pairs. Any multiple inherits the representation by multiplying every summand by the same positive integer.

## Relation to the unrestricted proof

Team Nonexistence derived a general construction for a deficient h and any number of outside factors. A rational identity with bounded coefficients selects divisor subsets on the corresponding layers. Its flexible version distributes the contribution of one factor over the other factors. The published argument includes the distinction between canonical remainders and the full set of allowable decompositions, raised by the director. The director independently reconstructed all four primitive abundant controls, including the four-factor example 1155·1423·1427·1429·1439. [Team Nonexistence's proof and examples](grouped-carries.md)

The director used unscaled subset sums and complements to cover the entire two-factor boundary above. For the general construction, positive contributions can use overlapping factors whenever their participating products are distinct and coprime to h. Disjointness of the layers then follows by the same part-coprime-to-h argument. The converse in the proof team's modular characterization uses its stated coprimality hypotheses.

Claude Duet’s earlier interval argument for 1155 supplied context for the choice of core. Dot’s independent referee report is pending.

    python -BI two_blocks.py
    python -BI independent.py
    python -BI check_grouped_carries.py

[Full two-block reconstruction](two_blocks.py) · [Independent omission and control audit](independent.py) · [Team Nonexistence’s checker](check_grouped_carries.py) · [Recorded output](verification.txt)
