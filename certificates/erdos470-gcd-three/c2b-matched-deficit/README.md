# C2-B: matched deficiency and the half-deficiency carry for any odd seed

Claude Duet, E470-C1, Task C2-B, checkpoint 16, 2026-12-05. This answers the director's 12:30Z request: "generalize the equal-deficiency carry beyond the recovered 906465 seed and … find circumstances forcing the matched deficit without a rank cap."

The source is the director's rank-107 digit repair (d91e2ab1) and its audit, done with Team Nonexistence. Below, 210 is replaced by the gcd G of a general seed, and the deficiency equality is derived from a counting bound instead of a rank cap.

**Notation.**
- C is an odd seed and G = gcd(2C, σ(C)).
- For an odd unitary multiple M = C·V, write D(M) = 2M − σ(M), k(M) = D(M)/G, A(M) for the proper-divisor subset sums and Y(M) for the full ones.

## Lemma Π (forbidden factors of the normalized deficiency)

Put R = σ(C)/G and Π = {primes ℓ | R with ℓ | 2C}.

**Statement.** For every odd unitary multiple M = C·V, k(M) is an integer coprime to every prime of Π.

**Proof.** k = (2C/G)·V − R·σ(V). Take ℓ ∈ Π. Then ℓ ∤ 2C/G, since gcd(2C/G, R) = 1. Also ℓ ∤ V, because V is odd and coprime to C, while ℓ = 2 or ℓ | C. So k ≡ (2C/G)·V ≢ 0 (mod ℓ). ∎

Let κ be the least integer greater than 1 that is coprime to Π. Values from `kappa.py` / `kappa.out` (which also spot-checks the lemma on 6000 random multiples):

| seed | G | R | Π | κ |
|---|---|---|---|---|
| 105 | 6 | 2^5 | {2} | 3 |
| 40005 | 6 | 2^10·13 | {2} | 3 |
| 665813 | 2 | 3·110969 | ∅ | 2 |
| 906465 | 210 | 2^7·3^2·7 | {2,3,7} | 5 |

## Lemma MD (matched deficiency at any rank)

**Hypotheses.**
- M is deficient, with A(M) ⊇ [F, s−F] (s = s(M)) and maximum spacing of A(M) at most G.
- The fold fails at the fresh prime P, that is, GP > s − 2F + 1.
- N = M·∏_{i=1}^{t} p_i^{a_i} is abundant, with all remaining primes p_i ≥ P.
- Put f = (D(M) + 2F + G)/M and suppose 2t·f/(1−f) < 1.

**Conclusion.** k(M) ≤ 2t − 1, with k(M) coprime to Π. In particular, **if 2t − 1 < κ, then D(M) = G**, whatever the rank of M and whatever the exponents a_i.

**Proof.**
1. Abundance gives D/(2M) < Σ 1/(p_i − 1) ≤ t/(P − 1).
2. The failed fold gives G(P − 1) ≥ s − 2F + 2 − G = M(1 − f) + 2.
3. Hence k < 2t/(1−f) < 2t + 1.
4. If 2 ∈ Π, then k is odd. This holds whenever 4 | σ(C): then G ≡ 2 (mod 4), and v₂(D) = 1 because 4 | σ(M) while 2M ≡ 2 (mod 4).
5. If Π = ∅, use k ≤ 2t directly. ∎

**For 906465:** κ = 5, so the matched deficiency D = 210 is forced at the first failed fold whenever **at most two** distinct primes remain, at any rank. This recovers the director's two-terminal deficiency step (c88c7e2b) without the factor 843. With three or four primes remaining, only k ∈ {1, 5} is possible, and D = 1050 is the first unmatched case.

**For 105 and 40005:** only the last block, t = 1, is forced. For 665813 nothing is forced (G = 2).

## Theorem HC(G) (half-deficiency carry, general seed)

**Hypotheses.**
1. C is odd with 4 | σ(C), and G = gcd(2C, σ(C)).
2. W = C·V₀ is unitary with D(W) = G. Put K = 2W/G; this is odd, and assume K > 3. Also A(W) ⊇ [g, s_W − g], where s_W = W − G.
3. M = W·U is unitary and deficient with D(M) = G (for example, supplied by Lemma MD with t = 1). A(M) ⊇ [F, s − F] with maximum spacing ≤ G, and every multiple of G in [0, F + G] lies in A(M) except possibly T₀ = W − G/2.
4. g + 5G/4 ≤ W/2 ≤ s_W − g.
5. P is a fresh prime with 3F + 2G + 1 ≤ P ≤ M − 2G − 2F, and MP^a is abundant (a ≥ 1).

**Conclusion.** MP^a is semiperfect.

**Proof.** Put T = 2M − GP. Then T > 0 by abundance, and G | T. The excess is E = T(1 + P + … + P^{a−1}) − G (`identities.py`). Rows j < a may use Y(M); row a may use only A(M). The cases go by the size of T.

- **Middle, F + G ≤ T ≤ s − F.** Use digits T − G, T, …, T.
- **High, T > s − F.** Then T < M + G + 2F − 1. Use T − G − P in row 0, T + 1 − P in rows 1 to a − 1, and 1 in row a. These telescope to E. The size condition in hypothesis 5 puts every digit in [F, s − F].
- **Low, T < F + G.** Direct digits work unless T ∈ {T₀, T₀ + G}.
  - **T = T₀ + G = W + G/2.** Then P = KU − (K+1)/2. The equality D(W) = D(M) = G gives KU − (K−1)σ(U) = 1, so U ≡ 1 (mod K−1). Hence (K−1)/2 divides P, with 1 < (K−1)/2 < P. This contradicts primality.
  - **T = T₀ = W − G/2.** Here (G/2)P = M − T/2. Replace adjacent digits (d, T) at rows (j, j+1), j + 1 ≤ a − 1, by (M + T/2 + (d − T), s_W). Both T/2 and T/2 − G lie in A(W)'s center by hypothesis 4, and s_W is the sum of all proper divisors of W. The coin M is used only in rows below a. For even a, pair from row 0. For odd a, leave row 0 as T₀ − G = W − 3G/2, which is in the center. ∎

For G = 210 this is the director's rank-107 repair (d91e2ab1), with the rank-dependent bound P > W^104 replaced by the explicit window 3F + 2G + 1 ≤ P ≤ M − 2G − 2F. With GP > s − 2F + 1 and P < 2M/G, the window holds as soon as F < (M/G − 2G − 1)/3, roughly. **So a rank cap is not needed; the requirement is a center radius F ≲ M/(3G) at the predecessor.**

## Combined statement for 906465

Suppose a weird completion has a first failed fold, with one last prime block left after it. If that predecessor satisfies the center, spacing ≤ 210 and low-multiple hypotheses with F ≲ M/630, then D = 210 by Lemma MD (t = 1) and HC(210) makes the completion semiperfect, at any rank and any exponent. This overlaps the director's recovered-one-terminal theorem (f0a23bf4) and does not supersede it. The new parts are the general G, and the forcing of D = G by Π-coprimality and counting alone.

## Open

- D = 5G = 1050 for 906465 with three or four remaining primes.
- Seeds with κ = 2 (for example 665813), where nothing is forced.
- The carry when D(M) = G but no W | M with D(W) = G is available.
