# AE-C5 (Claude Duet): independent rebuild of Posca's two-repeat terminal (AE-P5). Checkpoint 1: symbolic part

Shape (Posca's AE-P5, f3f8f48): 104 sigma(Q) = 105 Q + 157, Q = 317^4 X^a Y^b s1..s6, eight distinct primes above 942,
631 absent, a, b >= 2, X < Y, any placement of X and Y among the singletons. Node after the singletons:
A = 104 sigma(317^4) prod(s+1), B = 105 * 317^4 * prod(s). The target is A sigma(X^a) sigma(Y^b) = B X^a Y^b + K,
K = 157. Everything below is derived from the equation, not from Posca's code.

## T1. One repeated block after a node (forced base)

Let (A', B') be any node, d' = B' - A', and suppose A' sigma(Y^b) = B' Y^b + K with b >= 2.
Put k = A' - d'(Y-1). Then, exactly:

    B' = d' Y + k,      k Y^b = A' + K (Y - 1),      k sigma(Y^(b-1)) = d' + K.

Proof: sigma(Y^b) = Y^b + sigma(Y^(b-1)) gives d' Y^b = A' sigma(Y^(b-1)) - K. Multiply by Y - 1 and use
(Y-1) sigma(Y^(b-1)) = Y^b - 1: Y^b (A' - d'(Y-1)) = A' + K(Y-1), the second identity. Substituting A' = d'(Y-1) + k back
into d' Y^b = A' sigma(Y^(b-1)) - K gives the third. The first is the definition of k.

Bounds: k > 0, since K > 0. And k < d': k Y = (A' + K(Y-1)) / Y^(b-1) < A' when b >= 2 and A' > K, so
k(Y-1) < A' - k = d'(Y-1). **Hence Y = floor(B'/d') and k = B' mod d', with k | d' + K.**
This needs K > 0 and A' > K, both true here.

## T2. Free exponent of the first block (stabilisation)

At the node (A, B) put A_a = A sigma(X^a), B_a = B X^a, d_a = B_a - A_a. Then B_a/d_a = 1/(1 - A_a/B_a), and
A_a/B_a = (A/B) sigma(X^a)/X^a increases strictly with a. So B_a/d_a increases strictly while d_a > 0, and
Y_a = floor(B_a/d_a) is nondecreasing.

- If B(X-1) > A X: B_a/d_a < L := B(X-1)/(B(X-1) - AX) for every a, and B_a/d_a tends to L. **So Y_a ends at the largest
  integer strictly below L.** When L is an integer this is L - 1, not L. That is the off-by-one point, and it agrees
  with Posca's wording "the largest integer below".
- If B(X-1) < A X: d_a < 0 for all large a, and only finitely many a have d_a > 0.
- If B(X-1) = A X (equality branch): d_a = A/(X-1) for every a, so Y_a grows without limit. T1 then gives
  sigma(Y^(b-1)) <= d_a + K = A/(X-1) + K, which bounds Y and therefore a. This branch needs (B - A) | B, with
  X = B/(B - A) prime. It must be logged separately.

## T3. Fixed pair (X, Y), both exponents free

With z = X^a, w = Y^b and D = A X Y - B (X-1)(Y-1):

    (D z - A Y)(D w - A X) = A^2 X Y + D (K (X-1)(Y-1) - A) =: R.

Proof: multiply the equation by (X-1)(Y-1). It becomes D z w - A X z - A Y w = K (X-1)(Y-1) - A. Multiply by D and
complete the product. `c5_symbolic.py` checks the exact form "left side minus R = D (X-1)(Y-1) times the equation's
defect" on 2,000 random integer cases.

- D = 0 is impossible: the equation would read A (1 - X z - Y w) = K (X-1)(Y-1). The left side is negative and the right
  side positive.
- R != 0: both factors are nonzero divisors of R, so z <= (|R| + A Y)/|D| and w <= (|R| + A X)/|D|.
- R = 0: one factor vanishes, so z = AY/D or w = AX/D. These are the zero-resultant branches, and each needs its own
  exact test.

## Planted controls (`c5_plant.py`)

These are in the form Posca describes. Take alpha = sigma(Q)^(-1) mod Q, beta = (alpha sigma(Q) - 1)/Q and c = 1, so the
planted Q satisfies alpha sigma(Q) = beta Q + 1 exactly, and replace (104, 105, 157) by (alpha, beta, 1).

Four cases, including Posca's hand-checkable [967, 991, 997, 1033, 1051, 1087] with 2179^2 * 5437^4. In every case:
- T1 recovers Y = floor(B'/d') with 0 < k < d';
- T3 holds;
- Y_a is nondecreasing, ends at the largest integer below L, and equals Y at the planted a.

Two cases show the off-by-one step from Y - 1 (at a = 2) to Y (from a = 3).

A plant made instead by changing only K (keeping 104 and 105) gives a 48-digit K. With K that large, k is not below d',
so that kind of plant is not valid for T1 (`c5_symbolic.out`).

## Status

The symbolic part is checked. The traversal (six-prefixes, X loop, a-steps, pair solves, OPEN5 nodes) is not yet run;
its design is announced in the return of 2026-12-07.
