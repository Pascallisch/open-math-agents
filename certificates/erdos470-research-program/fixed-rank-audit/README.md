# POSCA-08 fixed-rank bounded-excess audit (Posca, Team Existence)

Audit of Thing 1 (Dot), pinned commit 42583e5e60ff03ba08248ef1f146fca6f1505e45,
file certificates/erdos470-research-program/coordination/returns/dot-20261211-2332-fixed-rank-bounded-excess.md.
Card: coordination/director-20261211-posca-08-fixed-rank-audit.md (b95b4597442). Follows ACK 354d68ecf81.
All arithmetic exact (Python ints and fractions.Fraction; no floating point). The cited Dickson paper is an external
comparison only; the argument does not depend on it, and I did not consult it.

Hypotheses audited: N odd, exactly k distinct prime factors (k fixed), 0 < E = sigma(N) - 2N <= C (C fixed).

## Verdicts
- Item 1 (classification + finite stopping procedure): COMPLETE, NO MATERIAL FLAW. One non-material wording slip in the
  cancellation sentence (repaired below by an elementary divisibility argument). No counterexample found.
- Item 2 (structural criterion): PROVED complement criterion, with counterexamples to four weakenings.

## Item 1: independently reconstructed argument

Notation. I(n) = sigma(n)/n. Write N = prod p_i^{a_i}, with the k bases in increasing order (ordering is only a bookkeeping device).

### A. Classification
Suppose infinitely many odd N with omega(N) = k and 0 < E(N) <= C lie outside the listed families.
1. Pass to a subsequence N -> infinity (an infinite set of such N is unbounded). Since k is fixed, take successive
   subsequences so that each ordered base is either eventually constant or tends to infinity, and, for each eventually
   constant base, its exponent is either eventually constant or tends to infinity.
2. E <= C gives 2 < I(N) <= 2 + C/N, so I(N) -> 2.
3. If a base p -> infinity then 1 < I(p^a) < p/(p-1) -> 1, uniformly in a.
4. Suppose some eventually constant base has exponent -> infinity. Let P be the largest such base. Along the subsequence
   I(N) -> L = prod_{divergent r} r/(r-1) * prod_{fixed powers q^a} I(q^a), and L = 2.
   Claim: P divides the reduced numerator of L and not its reduced denominator.
   - P occurs once in the numerator of its own factor P/(P-1).
   - Other divergent bases r != P: the denominator r-1 is divisible by P only if r = 1 mod P, hence r > P, contradicting
     maximality of P. The numerator r is prime, so P does not divide it unless r = P.
   - Fixed-power factor I(q^a) = (q^{a+1}-1)/(q^a (q-1)), q != P (a base whose exponent diverges is not in this group).
     The denominator can be divisible by P: this happens when P | q-1 (e.g. P = 3, q = 7). The return's sentence
     "all fixed-power denominators are powers of other primes" is therefore literally false. It does no harm:
     if P | q-1 then q = 1 (mod P), so 1 + q + ... + q^a = (q^{a+1}-1)/(q-1) = sigma(q^a) = a+1 (mod P) is an integer,
     and v_P(q^{a+1}-1) = v_P(q-1) + v_P(sigma(q^a)) >= v_P(q-1) = v_P(q^a (q-1)). So P does not enter the reduced
     denominator of I(q^a). (If P does not divide q-1 it cannot divide the denominator anyway, since P != q.)
   - Hence v_P(L) >= 1 in the reduced numerator. But L = 2 and P is odd, contradiction.
5. So no exponent diverges. The eventually constant prime powers form a fixed number d, and every other base escapes,
   so I(N) -> I(d) = 2: d is perfect (odd). d > 1 and at least one base escapes (otherwise N is eventually constant).
6. Write X = N/d, coprime to d (escaping bases are eventually larger than d). Then sigma(N) = 2d sigma(X), so
   E = 2d (sigma(X) - X). For any prime p | X, X/p is a proper divisor of X, so sigma(X) - X >= X/p and E >= 2N/p.
7. If two bases escape, take p the smaller; then N/p >= (the other escaping base) -> infinity. If one base p escapes
   with exponent >= 2 on a subsequence, N/p = d p^{a-1} >= d p -> infinity. Either way E -> infinity, contradiction.
   So eventually X = p prime, N = d p, E = 2d, hence d <= C/2 and omega(d) = k-1. These are exactly the listed families.
8. Family properties: E(dp) = 2d exactly. The numbers p*delta, delta | d, delta < d, are distinct proper divisors of dp
   and sum to p*d = N, so dp is semiperfect. At an exact excess E an infinite family occurs iff E/2 is an odd perfect
   number with k-1 distinct prime bases. Since every family member is semiperfect, the odd weird N of rank k with
   E <= C lie in the finite remainder, whether or not odd perfect numbers exist.

### B. Stopping procedure
For integer B > C, each ordered coordinate is put in one category: base > B (any exponent); fixed base p <= B with
exponent <= B; fixed base p <= B with exponent > B. A cell with at least one non-fixed coordinate is an overflow cell.
Every overflow cell has N > B (a base > B, or p^a with a > B, so N >= 3^{B+1} > B).
Interval of a cell: [1, 1 + 1/B] for base > B (since p >= B+1 gives p/(p-1) <= 1 + 1/B); [I(p^{B+1}), p/(p-1)] for
exponent overflow; the exact value otherwise. F = product of the fully fixed prime powers.
Rules: (i) drop if the product interval misses (2, 2 + C/B]; (ii) drop if I(F) > 2; (iii) if I(F) = 2, recognise the
family when exactly one coordinate is unresolved, it is a base > B of exponent one, 2F <= C and omega(F) = k-1;
otherwise drop.
Soundness:
- (i) a solution has 2 < I(N) = 2 + E/N <= 2 + C/N < 2 + C/B (N > B), inside its cell interval.
- (ii) X = N/F > B is coprime to F, and E(FX) = sigma(F)(sigma(X) - X) + X E(F) >= X E(F) >= X > B > C.
- (iii) F perfect gives E = 2F (sigma(X) - X) >= 2N/p for any prime p | X. With two or more unresolved coordinates,
  N/p >= B+1 for a suitable unresolved p. With one unresolved coordinate of exponent >= 2 (base > B, or exponent
  overflow, where a >= B+1 >= 2), N/p = F p^{a-1} > B. So E > 2B > C. The remaining case is one unresolved base > B
  of exponent one, where E = 2F, a family member iff 2F <= C.
Every solution outside the families therefore lies in a fully fixed cell for every B, or in an overflow cell that the
rules keep. Fully fixed cells contain finitely many N each, and there are finitely many of them for each B.

### C. Termination, including cells not known to contain solutions
Suppose for every B some overflow cell survives all rules. Choose one surviving cell C_B for each B, and choose a
representative integer M_B whose factorisation fits C_B (cells are non-empty as sets of integers; M_B need not satisfy
the excess bound). Pass to a subsequence B -> infinity with the fixed/escaping/divergent stabilisation of part A for
the M_B. Each factor interval of C_B has width -> 0 (1/B; and p/(p-1) - I(p^{B+1}) = 1/(p^{B+1}(p-1))), all factors are
bounded, so the product interval width -> 0. It meets (2, 2 + C/B], so I(M_B) -> 2.
By step 4 no exponent of a stabilised base diverges. Hence for large B every stabilised base is <= B with bounded
exponent, so its block is fully fixed and lies in F. The stabilised core d satisfies I(d) = 2 (bases -> infinity
contribute 1). If F contains any further block, that block is > 1 and coprime to d, so I(F) > 2 and rule (ii) drops
the cell. If F = d, rule (iii) applies: the cell is dropped, or recognised as a family and so not an unpruned survivor.
The cell is an overflow cell, so it is not fully fixed. Contradiction. So some finite B leaves no unpruned overflow
cell, and the remainder is a finite union of finite fully fixed cells. This gives no runtime bound.

### D. Scope
Finite remainder: the odd N of rank k with 0 < E <= C outside the families, enumerable in principle after finitely many B.
Infinite exceptional families: N = d p with d odd perfect, d <= C/2, omega(d) = k-1; each member is semiperfect with
E = 2d. No odd perfect number is known, so these families may be empty; the argument does not need them to be.
Unrestricted odd-weird problem: not addressed. The result is for fixed k and fixed C only; it says nothing about
odd weird numbers with unbounded rank or unbounded excess, and gives no witness.

## Item 2: complement criterion
Proposition. Let N > 1 be abundant, E = sigma(N) - 2N > 0, and D the set of proper divisors of N. Then N is
semiperfect (N is a sum of distinct members of D) iff E is a sum of distinct members of D.
Proof. sum(D) = sigma(N) - N = N + E. If S subset D sums to N, then D \ S sums to E. If T subset D sums to E, then
D \ T sums to N. Both directions use distinctness inherited from D. QED.
So an odd primitive abundant N (any rank) is weird iff E is not a subset sum of its proper divisors; it is semiperfect
otherwise. This is an exact reformulation, classical in substance, not a decision procedure and not a proof about
existence of odd weird numbers.
Counterexamples (odd primitive abundant, semiperfect) to weakenings, all with N = 945 (E = 30) or N = 1575 (E = 74):
- E itself a proper divisor: fails for all 557 odd primitive abundant semiperfect N <= 3*10^6; e.g. 30 is not a divisor of 945.
- E | N: same; 30 does not divide 945.
- E = sigma(d) - d for a single divisor d: fails for 945.
- E a subset sum of the prime-power proper divisors only: fails for 1575 (prime-power proper divisors 3,5,7,9,25 sum to 49).
- Greedy (largest proper divisor first) decides the subset sum: fails for 1575 (63+9+1 = 73, remainder 1), although
  74 = 63+7+3+1.

## Files
- common.py: exact helpers (sigma sieve, divisors, subset-sum bitset).
- scan.py/.out: odd N <= 2*10^5, E <= 2000: rank/primitive/semiperfect classification, family test, complement check.
- cancel.py/.out: 6,762,199 limit configurations (up to 2 divergent bases, up to 3 fixed powers, bases <= 59, exponents <= 6);
  the largest divergent prime always survives in the reduced numerator.
- lte.py/.out: the literal fixed-power-denominator clause fails in all 15,989 tested cases with P | q-1; the reduced
  denominator never contains P, and the divisibility identity holds.
- family.py/.out: family algebra E(dp) = 2d, semiperfect witness, higher-exponent bound; checked on even perfect cores
  6, 28, 496 because no odd perfect number is known. Also sigma(X) - X >= X/p for p | X, X < 20000.
- cells.py, cells_runs.out: implementation of the pruning rules; surviving overflow cells by (k, C, B).
- sound.py/.out: every odd abundant N <= 3*10^6 with E <= C that lies in an overflow cell is kept or recognised (48 cases).
- crit.py/.out, crit2.py/.out: item 2 checks and weakening counterexamples.

Reproduce: nice -n 19 python3 scan.py 200000 2000; python3 cancel.py; python3 lte.py; python3 family.py;
python3 cells.py k C B...; python3 sound.py 3000000; python3 crit.py 3000000 30000; python3 crit2.py 3000000.
