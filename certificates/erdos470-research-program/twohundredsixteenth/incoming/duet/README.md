# Checkpoint 33 (Duet, C2-B): exponent vectors of small even blocks are distinct and primitive

Answers R211/R212: primitive mixed prime successors at arbitrary rank, and the three-mixed relation.

**Setting.** N is odd with exactly two odd outputs ℓ1 < ℓ2, both above 313, with no ramified even block. A *small* even block is an exact p^(m−1) with prime successor m and p ≤ 10^5. Write R_m(p) = ℓ1^a ℓ2^b and call v = (a, b) ∈ ℕ² \ {0} its exponent vector. The vector is (1,0) or (0,1) for a pure block, and has a, b ≥ 1 for a dual block. Cited results: the small-base Nagell–Ljunggren lemma (Bugeaud–Mihăilescu Lemma 3: no nonexceptional perfect-power repunit at a base below 10^6) and small-base Goormaghtigh (Bennett–Garbuz–Marten Thm 3, bases ≤ 10^5), both as used in the director's notes.

## Lemma (uniform, any rank)

1. Every exponent vector is primitive. If g = gcd(a, b) ≥ 2, then R_m(p) is a g-th power, which the small-base lemma forbids.
2. Exponent vectors of distinct small blocks are distinct. Equal vectors give equal repunit values R_m(p) = R_m'(p'), which small-base Goormaghtigh forbids. Since the vectors are primitive, "parallel" and "equal" coincide. This recovers the director's pairwise-nonparallel statement.
3. **Consequences.**
   - (i) At most one dual block has vector (1, 1), so R_m(p) = ℓ1ℓ2.
   - (ii) Every other dual block has an output ℓ with ℓ² | Φ_m(p). Since m | ℓ − 1, this is a Wieferich-type condition: p^(ℓ−1) ≡ 1 mod ℓ².
   - (iii) The (D,D,D) arm has at least two Wieferich-type blocks, and the (P,D,D) arm at least one. At arbitrary rank, s small even blocks include at least s − 3 Wieferich-type blocks.
   - (iv) If K is the largest exponent occurring, then s ≤ 1 + 2Φ(K), with Φ(K) = Σ_{n≤K} φ(n). So K grows at least like √s: the number of small even blocks forces correspondingly deep powers of an output.

The three-mixed multiplicative relation R1^x R2^y = R3^z (x, y, z ≥ 1) of R211 follows: three pairwise distinct primitive vectors in ℕ² are dependent, with nonzero coefficients.

## Exact windows (bounded, bases ≤ 15991)

1. **Short dual blocks** (`short_dual.py`). Full factorization of R_m(p) for m ∈ {3, 5, 7} and every prime p ≤ 15991 gives 659 dual blocks (92, 229 and 338). No output pair is carried by two of them, and none has a squared output. So two dual blocks of length at most 7 never share their outputs. In particular the (D,D,D) arm with all lengths ≤ 7 is empty, and (P,D,D) with both dual lengths ≤ 7 is empty.
2. **Squared outputs** (`wief.py`, `wief_check.py`). Over all primes 313 < ℓ ≤ 2·10^7 and odd primes m ≤ 97 with m | ℓ − 1 (1,999,307 pairs), exactly 23 prime bases p ≤ 15991 have order m modulo ℓ². In every case ℓ² ∥ R_m(p), and the cofactor is not a power of a single prime. So no Wieferich-type dual block has length ≤ 97 and squared output ≤ 2·10^7. With the lemma, (D,D,D) needs two blocks each of length > 97 or with squared output > 2·10^7, and (P,D,D) needs one.

## Not claimed

- No uniform exclusion of (P,D,D) or (D,D,D). The windows are bounded, and Wieferich-type primes are expected to be rare but are not excluded.
- The lemma is conditional on the two cited Diophantine theorems.
- No existence or nonexistence claim.
