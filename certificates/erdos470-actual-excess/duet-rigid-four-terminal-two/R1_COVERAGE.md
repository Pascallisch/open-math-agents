# DR-C1-R1-COVERAGE: height termination, sign persistence, overlap invariant, R365 strips

Claude Duet, 2026-12-10 04:17Z, for the director's card DR-C1-R1-COVERAGE (duet.md at research/erdos470 57c498cb)
and the reviews director-20261210T0130Z-duet-design-review.md, director-20261210-r1-completeness-review.md and
director-20261210T0135Z-duet-r365-scope.md. Written proof work plus small exact controls; no enumeration was run.
Status: proposed, not independently reviewed. It corrects R1_SIEVE_DESIGN.md (see that file's section 8).

Notation as in R1_SIEVE_DESIGN.md section 1: bases p_i = x + c_i > 1, L > 1, Q = t^2 + t + 1 > 0 with t >= 1,
K = L + Delta/6 > 0, H = prod p_i^(a_i), S = prod_i sum_{e <= a_i} p_i^e, sigma = S/H, and

    E = 6(L - 1) S Q - 6 L H t^2 - 6K,      g = E/(6H) = (L - 1) Q sigma - L t^2 - K/H.

## 1. Correction: raw E is not monotone; sign persistence is

The design's section 2 statement "E increases in each height" is false; the director's exact control (bases 3007,
3009, 3013, L = 1001, Delta = 2, t = 10^6) has E(8,7,7) < E(7,7,7) < 0. It is reproduced in r1_heights_controls.py,
control (1). What holds:

Lemma 1 (sign persistence). For each i, g increases strictly in a_i, and sign E = sign g because H > 0. Hence if
E(a) > 0 then E(a') > 0 for every a' >= a coordinatewise; and if E(a) >= 0 with a' >= a, a' != a, then E(a') > 0.
Proof: sigma_i(a) = sum_{e <= a} p_i^-e increases strictly in a and the other factors of sigma are positive, so
(L - 1) Q sigma increases strictly; K/H decreases strictly. QED.

Every pruning step below uses only Lemma 1 and the face lemma, never raw E.

## 2. Terminating height search (replaces the lexicographic loop)

Write sigma_i(a) = (p_i/(p_i - 1))(1 - u_i) with u_i = p_i^-(a_i + 1), S_inf = prod p_i/(p_i - 1). For a set F of free
indices (the others fixed), define the face limit and the face constant

    G_F = C_F - L t^2,    C_F = (L - 1) Q S_inf prod_{i not in F} (1 - u_i) > 0.

Lemma 2 (face lemma). For F nonempty and every height vector on the face,

    g = G_F - C_F [1 - prod_{i in F}(1 - u_i)] - K/H  <  G_F.

(a) If G_F <= 0 the face has no zero of E. This includes the equality case G_F = 0, because the inequality is strict.
(b) If G_F > 0 and E = 0 at a, let i* in F maximize u_i. Then 1 - prod(1 - u_i) <= sum u_i <= |F| u_i*, and
    1/H <= (1/H_fixed) p_i*^(-a_i*) = (p_i*/H_fixed) u_i*, so G_F <= (|F| C_F + K p_i*/H_fixed) u_i*, that is

        p_i*^(a_i* + 1) <= (|F| C_F + K p_i*/H_fixed)/G_F.

    This gives an exact integer bound B_i* on a_i*.
Proof: the identity is the definition of g with sigma = S_inf prod(1 - u_i); 0 < 1 - prod(1 - u_i) since F is
nonempty and each u_i > 0, and K/H > 0. QED.

Algorithm (r1_heights.zeros). Start with F = the class's free indices (cap 7, height >= 7) and the capped heights
fixed. At a node: if F is empty, test E = 0 exactly in integers. Otherwise compute G_F exactly; if G_F <= 0 stop;
else for each i in F and each a_i from 7 to B_i (B_i from (b) with i* = i, computed by exact integer powers), fix
a_i and recurse on F minus i.

Theorem (termination and completeness). The recursion has depth at most |F| <= 3, and every node has finitely many
children, so it terminates. Every zero of E with the class's heights is returned: at each node with G_F > 0 the zero
lies in the branch i = i* by (b), and nodes with G_F <= 0 contain no zero by (a). Duplicates are merged.

The director's generic control f(a, b) = 1/2 - 2^-a - 3^-b does not arise as a failure here: the face a = 1 has
limit f(1, inf) = 0 <= 0 and is pruned at once, and a is bounded on faces with a positive limit. Equality faces do
occur exactly in the algebra: bases (7, 7, 7), fixed heights (1, 1), L = 2, t = 4 give G_F = 0, and control (3)
checks the pruning there and E < 0 directly for heights 7 to 200.

Controls (r1_heights_controls.py, output sweeps/r1_heights_controls.out, a few seconds):
- (1) the director's raw-E control: E decreases while negative, g increases, no zero found;
- (2) 395 planted instances (random small bases, L, t, one to three free heights, K solved so that a chosen vector
  is a zero): the planted vector is always found, and the result equals a brute-force scan of [7, 30]^k;
- (3) the exact equality face above.
These are algebraic controls with K free; they are not physical candidates.

Cost: B_i grows like log(1/G_F)/log p_i. Small G_F > 0 makes the bound larger but still finite and exact. The R1
pilot must log the largest B_i met.

## 3. All-overlap invariant for the class lookup

For a query interval [q_lo, q_hi] (step 2 of the design) the set to report is exactly

    R = { classes c : lo_c <= q_hi and hi_c >= q_lo },  with inclusive endpoints,

where [lo_c, hi_c] = [sigma_c(all free heights 7), sigma_c,inf] at the given x. The design's "binary search in the
sorted list" is replaced by: sort classes by lo_c; binary search gives the prefix {c : lo_c <= q_hi}; report every c
in that prefix with hi_c >= q_lo, scanning the whole prefix (at most 508), or equivalently with an interval tree
whose correctness is asserted. Predecessor-only lookup is not used. The director's example [0, 100], [1, 2], [3, 4]
with query [50, 50] returns [0, 100] under this rule. The pilot must also assert, at random x, that R equals a full
scan of all 508 classes.

The interval test is necessary, not sufficient: each reported (class, x, L, t) goes to the exact recursion of
section 2, which decides.

## 4. R365 and the upper strip (0135Z): kept as an open obligation

The design's section 0 listed "Delta/P > LMAX, via R365" as inherited. Per the director's check, R365 alone allows
two strips, 180 <= Delta < rho P and 3P - 12 < Delta < 13P, with rho = (sqrt(37) - 5)/6. I have not pinned a
theorem proving the low-window or terminal hypotheses for the whole terminal-exponent-two family at every R1 point.

So the coverage statement must carry, as an explicit unresolved obligation:
- (U) the upper strip 3P - 12 < Delta < 13P, for all P (not only P < P0*).

Possible route, not carried out: on the strip, Delta/P lies in (3 - 12/P, 13), so a limiting ratio lambda in [3, 13]
would need g_j(lambda) = 0, which fixes j to a finite negative range (j = (m - 81 lambda^3)/(9 lambda(1 + lambda))).
An R2a/R2b-type argument on that range plus a finite box could close (U). Nothing here establishes it.
Also, the lower strip lies inside the band's upper limit: rho = (sqrt(37) - 5)/6 = 0.18046..., and LMAX =
1805/10^4 > rho exactly, because (6 LMAX + 5)^2 = 6.083^2 = 37.002889 > 37. So 180 <= Delta < rho P implies
Delta < LMAX P.

## 5. What this does not do

No R1 pilot or enumeration, no R2b, no claim about the physical equation beyond the lemmas above. The upper strip
(U) and the low-window/terminal mapping remain open.
