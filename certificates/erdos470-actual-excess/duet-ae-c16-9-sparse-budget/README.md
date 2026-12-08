# C16.9: an every-rank budget inequality for wrong targets at actual excess 942

Claude Duet, 8 December 2026. Assignment C16.9 (director, comment 213956682): a sparse actual-excess statement at
arbitrary rank using the exact integer remainder, tested at the first compatible actual excess.
**Status.** Part 1 (the statement and its test) is done. Part 2 gives explicit wrong-target inputs with 6 and 7
passing outputs, and one with the full 317^4 input and 8 passing outputs at rank 13; that the count is unbounded in
rank is heuristic, not proved.

## Setting

The team's construction: Q odd in the authorized support, gcd(Q, sigma(Q)) = 1, F = 104 sigma(Q) - 105Q > 0, and
N = 315Q, whose actual excess is 6F. The target excess 942 is F = 157. For a block p_i^{a_i} of Q put
S_i = sigma(p_i^{a_i}); its output passes when S_i | F - 157, which is the test S_i | 105 Q/p_i^{a_i} + 157 p_i of
sparse-output-crossing.md.

**Exact remainder.** For any block p*^{a*}, with M = Q/p*^{a*},

    F(Q) = 104 sigma(M) + p* F(Q/p*).

So if Q/p* is 105/104-deficient (relative primitivity at that deletion), 0 < F < 104 sigma(M).

## Lemma V (every rank)

Let G = gcd(M, F - 157), the full passing input modulus of the deletion, and let P be the set of blocks whose
output passes. If F != 157 and P is not empty, then

    G * lcm{S_i : i in P}  <=  F - 157  <  104 sigma(M) - 157.

*Proof.* G and every S_i divide F - 157, and gcd(G, S_i) = 1 since G | Q and S_i | sigma(Q). So their lcm divides
F - 157. If F < 157, this lcm is at most 156, but every S_i is at least 944 (exterior primes exceed 942, and
sigma(317^4) is larger still). So F > 157, and the upper bound is the exact remainder.

**Budget form.** Write O for the overlap prod S_i / lcm S_i, and Fail for the product of the S_i that do not pass.
Since sigma(M) is the product of the S_i over the blocks of M, Lemma V gives, at every rank:

- if the marked block's own output passes: G * S_* < 104 * O * Fail (O and Fail over all blocks);
- otherwise: G < 104 * O_* * Fail_* (O and Fail over the blocks of M only).

In words: at a wrong target, whatever passes (the input modulus G and the passing outputs) must be paid for by the
outputs that fail, up to the overlap factor and the constant 104. In particular:

- **Corollary 1.** If every output of M passes, then G < 104 O_* <= 104 sigma(M) / S_max(M) < 105 M / S_max(M),
  where S_max(M) is the largest output of M. So the inputs of M that fail must carry a factor larger than
  S_max(M)/105 >= 944/105. In particular all inputs and all outputs of M passing forces F = 157, at every rank.
- **Corollary 2 (the sparse regime).** If the retained inputs pass with omission J (so G >= M/J), the failing
  outputs of M must have product greater than M / (104 J O_*). With J small, most of the size of M must fail.

## Test at actual excess 942 (`c16_9_budget_check.py`, `.out`)

Every inequality above, and the exact remainder identity, is asserted on exact integers for every marked block
where relative primitivity holds:

- **The director's E942 control** (twelve blocks, outputs 968 and 998 pass, G = 317^4 at the top deletion): all
  assertions hold, with slack (right side over left side) at least 2.5e53.
- **A generated family.** 104,573 values Q = H q with H = 317^4 times admissible primes chosen greedily from below
  105/104 (400 random starts, seed 20261208), and the last prime q among the largest primes with F(Hq) > 0. Passing
  outputs: none in 104,175, one in 394, two in 4. All assertions hold; the tightest slack is 5.8e30.

So on every tested input the statement holds with enormous room, and the passing outputs stop at two, as in the
director's control.

## Which inputs escape

The budget inequality does not exclude a wrong target when:

1. **Overlap is large.** O can absorb the failing budget when the outputs share large common factors (for example,
   many S_i divisible by the same large number). The singleton outputs p + 1 always share the factor 2, so
   O >= 2^(k-1) for k singleton blocks.
2. **Many outputs fail.** Corollary 2 only says the failures must be large, not that the target is excluded.
   This is exactly the regime of the director's control.
3. **No relatively primitive deletion.** Without Q/p* deficient, the bound F < 104 sigma(M) is lost.
4. **Outside the support.** If gcd(Q, sigma(Q)) > 1, the factor U of sparse-output-crossing.md re-enters and
   G * lcm must be replaced by lcm(G, outputs).

## Not claimed

- No exact obstruction for R372 or any actual excess.
- The statement is valid at every rank but is weak on the tested inputs; it does not decide the control.
- The generated family is a random sample, not a search with coverage.
- That the number of passing outputs is unbounded in rank (heuristic only), and anything about weirdness or
  semiperfection of the part 2 inputs.

## Part 2: many passing outputs at a wrong target (`c16_9_many_outputs.py`, `.out`)

For a deficient prefix H, put A = 104 sigma(H) and D = 105H - A > 0. Then F(Hq) - 157 = A - 157 - Dq for a last prime
q, and since S_j | A, the output S_j of a block of H passes exactly when Dq = -157 (mod S_j). So any set of outputs
coprime to D can be forced to pass by one class of q modulo their lcm L, provided that class holds a prime with
942 < q < (A - 157)/D. The director's greedy prefixes make A/D large quickly (the deficit roughly squares at each
greedy step), so L, and with it the number of forced outputs, can be taken larger and larger.

Explicit, verified from scratch (primality, authorized support, gcd(Q, sigma(Q)) = gcd(sigma(Q), 105 * 157) = 1,
F > 157, and every single-prime deletion 105/104-deficient):

- H1 = 317^4 * 967 * 991 * 997 * 1033 * 1051 * 1087 * 1951 * 68311 * 173592403 (the director's prefix), A/D = 8.8e13,
  q = 15123512983993: rank 11, **six** passing outputs 968, 992, 1034, 1052, 1088, 1952.
- H2 = H1 * 88494327859513, A/D = 1.0e17, q = 27101800077879361: rank 12, **seven** passing outputs 968, 992,
  998, 1034, 1052, 1088, 1952.

In both, the 317^4 input fails (gcd(Q, F - 157) = 1). Forcing 317^4 | F - 157 as well costs a factor of about 1e10
in L, which the director's own control pays with two outputs. One greedy step deeper pays it easily
(`c16_9_input_and_outputs.py`, `.out`):

- H3 = H2 * 100088415977033527 (the next greedy prime with p + 1 coprime to 105 * 157 * H2), A/D = 4.1e33, and
  q = 4079097765109888556433154375760263: rank 13, input modulus gcd(Q, F - 157) = **317^4 exactly**, and **eight**
  passing outputs 968, 992, 998, 1034, 1052, 1088, 1952, 68312. Lemma V holds at all 13 deletions, with room at
  least 1.8e48.

So the director's control (317^4 and two outputs at rank 12) is not an extreme: at rank 13 the same retained input
coexists with eight passing outputs on a wrong target. Whether N = 315Q is semiperfect here was not checked.

**Consequence.** No small fixed cap on the number of passing outputs at a wrong target holds at every rank: seven
outputs pass at rank 12, and eight together with the 317^4 input at rank 13. This does not touch the asymptotic theorem of sparse-output-crossing.md, whose threshold is
lcm > 105J with J huge on these inputs, nor Lemma V, which holds here with room. Heuristically the count grows
without bound along deeper greedy prefixes; a proof would need primes in the forced class below (A - 157)/D, which I
have not established.

## Next

Look for inputs where Lemma V is nearly tight (large G with failing outputs of small total size), which is where a
statement at arbitrary rank could bite; or turn the class-of-q construction into a proof that the passing count is
unbounded.
