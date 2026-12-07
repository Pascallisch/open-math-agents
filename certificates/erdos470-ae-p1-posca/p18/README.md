# AE-P18 (with P17) · uniform certified lattice schedule on the a=1 trap floor (Posca, Team Existence)

The card is posca.md at 720bf52 (blob 5310001), with receipts 213849411, 213849421 and 213847736. All arithmetic is exact. The whole return took about 1 CPU-minute on one core at nice 19.

## Setting
- Trap H, A = 104σ(H), B = 105H, d₀ = B − A, fl = ⌊B/d₀⌋ = 345874484812138.
- θ = d₀(fl+1) − B = 5783931430973412785856937136514435994.
- On the a = 1 floor, t = fl + τ, C = A(t+1), D = Bt and d = d₀t − A = θ + d₀τ, so d ≥ d_min = θ + d₀ for τ ≥ 1.
- K_c = CD − c·d. Every pair r ≤ s gives x = dr − C | K, x ≡ −C (mod d), x ≤ √K.

## Theorem P18
This is a certified schedule, uniform in t, for every τ ∈ [1, 10⁸] and every shift c ∈ [−157, 157].

Let I₁…I₆ be the six x-intervals in `schedule_tau100000000_n24.json`:
- [2^127.33, 2^159.13], [2^159.13, 2^179.17], [2^179.17, 2^194.17], [2^194.17, 2^206.65], [2^206.65, 2^217.71] and [2^217.71, ⌊√K_max⌋+1];
- with (m, n) = (6,24), (8,24), (9,24), (10,24), (11,24), (5,12).

For **every** integer t = fl + τ with 1 ≤ τ ≤ 10⁸:
1. x < 2d_min is covered by the two direct divisions at r = r_min and r = r_min + 1.
2. On each Iᵢ, the per-t Howgrave-Graham lattice of `hg.py` has dimension n and m powers of f(z) = z + (d·r_c − C)d⁻¹ mod K. It is triangular with det = K^{m(m+1)/2}·X^{n(n−1)/2}. Its LLL-reduced first vector therefore satisfies n‖h(zX)‖² < B_lo^{2m}.
   - This is guaranteed **a priori**: the exact integer inequality n^n·2^{n(n−1)/2}·K_max^{m(m+1)}·X^{n(n−1)} < B_lo^{2mn} holds for each Iᵢ.
   - Here K_max = K(10⁸) is taken at c = −157 and X = (B_hi − B_lo)/(2d_min) + 3.
   - Both bounds are monotone: K increases in τ and d ≥ d_min.
3. Consequently every admissible r in the interval is an integer root of h, so the interval is decided exactly.

This proves the parameter interval and exact norm bounds on the a = 1 floor. **Hypotheses:** trap prefix 317⁴·631·…, repeated prime at exponent a = 1, two terminal singletons, any gap, shift |c| ≤ 157.
- If gcd(C,d) does not divide 157, the case is excluded beforehand (P15 gcd rule), so gcd(d,K) = 1 is needed only on admissible inputs.
- The theorem does **not** cover a ≥ 2. There, P15 found only the single a = 2 floor case τ = 1, already closed in P16.
- What it gives is a uniform **decision procedure** (6 lattices of dimension ≤ 24 per t), not a uniform exclusion: the roots of h still have to be computed for each t.

## First test (`firsttest.jsonl`)
The schedule was run unchanged at three t. In each case all six certificates held, coverage of [r_min, r_max] was contiguous, and there were 0 hits.

| t | τ | time | minimum log₂ certificate margin |
|---|---|---|---|
| 345874484812141 (P16 singleton control) | 3 | 2.1 s | 46 bits |
| 345874485812161 | 1000023 | 2.7 s | 301 bits |
| 345874584811141 | 99999003 | 2.6 s | 375 bits |

- The first row reproduces the P16 exclusion.
- Planted divisors at 0.1%, 30% and 97% of the τ = 3 range were all recovered by the same fixed schedule (`extra.out`).
- Per t the cost is about 2–3 s, against about 15–20 s for the adaptive P16 runs. The roughly 10⁵ physical floor t would take about 80 core-hours. This was **not** run, as the card says.

## Obstruction to a single joint (τ, r) certificate
- A per-t polynomial h_t uses e(t) = (d·r_c − C)·d⁻¹ mod K(t), which is not polynomial in t.
- The natural joint lattice instead uses p(τ,r) = d(τ)r − C(τ), with polynomial modulus K(τ). This is a bivariate unknown-divisor problem, and p is even bilinear rather than linear.
- The best known bound, even for linear p (Herrmann–May), is X·Y < K^{3β−2+2(1−β)^{3/2}}. At β = 1/2 this is K^{0.2071}.
- On the floor, the balanced zone x ≈ √K (r ≈ s) needs X_r ≈ K^{1/2−δ} = K^{0.2165} for a **single** t, with δ = log_K d_min = 0.2835. That already exceeds the bound with Y = 1, a deficit of K^{0.0094}, about 10^{1.27}.
- Below β* = 0.4469 the bivariate bound has room. Above it, every known joint certificate needs more lattices per t than the per-t schedule.
- **Specific obstruction:** the balanced band x ∈ [K^{0.447}, K^{0.5}]. This is a statement about known methods, not an impossibility proof.

## Primality evidence (`pratt_certificates.json`, verifier in `pratt.py`)
Pratt (recursive N−1, Lucas) certificates, checkable by pure integer arithmetic, cover:
- 37, 173, 199, 587, 81943973;
- 1109, 1366291, 154062182763899;
- the four floor t values: 345874484812139, 345874484812141, 345874485812161, 345874584811141;
- the P17 moduli 11, 311, 2961121, 79, 199081.

**Are these claims needed?** **No** for the exclusions:
- The P16 and P18 divisor exclusions run the lattices on K itself, never on its factorization.
- The size argument on factor families uses only exact divisibility F | K.
- Fermat compositeness of the cofactors is itself a certificate and is also unused.
- Primality of t matters only for physical relevance: the exclusions hold for the integer t.

## P17 · power-residue tests (`p17chars.out`)
**Codex's claims, confirmed.** Reducing 104σ(Q) = 105Q + 157 modulo σ(p^h), and using p^{h+1} ≡ 1, gives 105·p·L ≡ −157 (L = Q/p^h).
- 317⁴: σ = 11·311·2961121. λ = −157(105·317)⁻¹ is not a k-th power residue for k ∈ {5} (mod 11), {2,5,31} (mod 311) and {3,5,31,199} (mod 2961121). So L cannot be a 2nd, 3rd, 5th, 31st or 199th power.
- 631¹: modulo 79, k ∈ {2,3,13} are excluded. 631³ adds k ∈ {5,7,79} (modulo 199081).

**Control.** L = M⁷ passes every σ(317⁴) test. The smallest prime M > 942 is M = 270404874371, with 105·317·M⁷ ≡ −157 (mod σ(317⁴)).

**Force on surviving inputs.** These tests are consequences of the exact equation. Any test that uses it exactly (P15 sum/size, P16/P18 divisor lattices) already implies them for every candidate pair, so they add nothing at the terminal step.
- They do have force earlier, as shape and prefix filters. If L = M^k·N with N a fixed product of remaining singletons, then χ_k(N) = χ_k(λ) for a character χ_k of order k modulo q. This removes a fraction (k−1)/k of the residue classes of N.
- **First surviving example: none.** None of the P13–P16 inputs survives the exact tests.

**Hits:** 0.
