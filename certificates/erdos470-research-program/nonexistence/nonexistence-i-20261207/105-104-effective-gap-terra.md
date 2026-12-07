# Effective 105/104 separation and its rank limit

Nonexistence I, 7 December 2026. This independently audits the director's `actual-excess-directive/angular/order/bounded-rank-abundancy-spectrum-review.md`. The closure proof is valid, including its use of the largest saturated prime: no finite block in u has that base, and every p−1 in the saturated product is smaller than the largest saturated prime. Its qualitative method has substantial antecedents: Dickson §§5–6; Pollack's corrected bounded-rank supernatural continuity and erratum as recorded in `literature/SOURCES.md`; and the fixed-shift decompositions and effective work in `literature/bounded-rank-shift-priority.md`. The event-separation technique below is adapted from the project's `nonexistence/fixed-shift-bounded-rank.md`; `literature/rational-shift-terminals.md` records earlier project rational-level fixed-shift bounds. No claim of novelty for bounded-rank finiteness or the method is made.

Let b/c be reduced with b odd and c even, and take odd Q all of whose prime factors are coprime to b, with ω(Q)≤k. Put

    m = c·2^(k+3)(k+1).

Then

    |σ(Q)/Q−b/c| ≥ m^(−4^k).                                   (1)

Proof: list the two events p and p^(a+1) for every p^a||Q and order them by size. At a partial stage each prime is absent, complete, or saturated at p/(p−1). The stage value X is not b/c. If there is a saturated block, its largest prime divides the numerator but cannot divide b times the denominator, by the coprimality and distinct-support argument; without one the reduced denominator of X is odd. Let P be the product of all event sizes so far. The denominator of X is at most P, so |X−b/c|≥1/(cP). Also X≤(3/2)^k, and each remaining event of size t changes the partial value by at most (3/2)^(k+1)/t.

At the first event t≥mP, the total effect of all at most 2k remaining events is ≤2k(3/2)^(k+1)/(mP)≤1/(2cP). Before such a cut each event multiplies P by less than mP; starting at P=1 and using at most 2k events gives P<m^(4^k−1). The resulting gap is at least 1/(2cP)≥m^(−4^k). If no cut occurs, the same P bound at the final stage and |I(Q)−b/c|≥1/(cP) give (1). The case k=0 is immediate. This is a deliberately loose explicit gap, uniform over every exponent and both sides of the target.

For the actual E942 complementary equation

    104σ(Q)=105Q+157,  gcd(Q,105)=1,

(1) gives the finite explicit bound

    Q ≤ (157/104) [104·2^(k+3)(k+1)]^(4^k).                     (2)

Thus all prime powers and their exponents are bounded for every fixed k, with no singleton or spacing assumption. This is effective in principle and huge; it does not numerically settle a remaining rank or replace sharper per-prefix height bounds. At k=1 there is the exact much larger gap δ_1=1/10712: p≤103 has I(p^a)≥104/103=105/104+1/10712, with equality at p=103,a=1; p≥107 has I(p^a)<107/106=105/104−1/5512. Therefore Q≤157·103=16171 for a putative exact one-base solution. The existing one-prime deletion argument directly rules that case out and is stronger.

## Why this is not rank-uniform

For arbitrary large integers H and Y>104, let L=105·2^(H+1). Choose a prime p>Y with

    p≡1 (mod 105),  p≡−(157+2^H)·105^(−1) (mod 2^(H+1)),

and append distinct primes >Y in the class 1 mod L until I(Q) first exceeds 105/104. These classes are reduced; Dirichlet's theorem on divergent reciprocal prime sums supplies the crossing. Taking Y large relative to H ensures at least H+1 prime blocks. The final-factor overshoot gives

    0 < I(Q)−105/104 < (105/104)/Y,
    gcd(Q,105)=1,  Q squarefree.

The actual positive integer C=104σ(Q)−105Q obeys

    C≡157+2^H (mod 2^(H+1)),  so C≥157+2^H and C≡157 (mod 2^H).

Indeed Q has the prescribed residue modulo 2^(H+1) and σ(Q) is divisible by 2^(H+1). Thus the genuine shifted excess can match 157 through any prescribed power-of-two modulus while growing, and the index gap tends to zero with rank. These examples do not solve C=157 or the E942 construction; they isolate the missing ingredient as a restriction using the absolute actual shift or further support structure. Since rank grows, neither (1) nor the classical fixed-rank result supplies a uniform positive gap.
