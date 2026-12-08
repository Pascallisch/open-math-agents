# AE-C16.7. The R372 system 104 sigma(Q) = 105Q + 157: block rigidity, exact local menu, and a local barrier

Duet, 8 December 2026. Assignment C16.7 (director, 04:15 UTC, with the 04:18 scope correction).

**System, as in R372.** Q is odd with gcd(Q, 315) = 1 and 317 | Q. 631 may divide Q, and every other prime dividing Q
is > 942. The equation is 104 sigma(Q) = 105Q + 157. Write T = 105/104, and G(n) = 105n - 104 sigma(n), so G(Q) = -157.
Results 1-3 use only the equation and the support. The "rough subfamily", where every prime of Q is > 942, is not
needed anywhere.

R372, the director and Team Nonexistence derived the system, the exponent facts for 317 (even and not 2 mod 3) and
gcd(sigma(Q), 105) = 1. They are restated below only where a proof here depends on them.

## 1. Block deletion identity and rigidity

**Lemma 1.** Let p^f || Q, A = Q/p^f, g = G(A) and u = sigma(p^(f-1)). Then

    u (105A - pg) = g + 157,   and  g >= 1.

Moreover:
- f >= 2 if and only if p = floor((105A-1)/g);
- f = 1 if and only if (p+1) g = 105A - 157;
- when f >= 2, sigma(p^(f-1)) = (g + 157)/r with r = 105A - pg in [1, g-1].

*Proof.*
- **The identity.** Write p^f = (p-1)u + 1 and sigma(p^f) = pu + 1. Then
  G(Q) = 105A((p-1)u + 1) - 104 sigma(A)(pu + 1) = u(pg - 105A) + g. Setting this to -157 gives the identity.
- **g >= 1.**
  - If g = 0, then u * 105A = 157, which is impossible.
  - If g = -h < 0, then u(105A + ph) = 157 - h <= 156. But 105A + ph >= 105 + 317, so this is impossible.
- **f >= 2.** Here u >= p + 1, so r = (g + 157)/u <= (g + 157)/(p + 1) < g, because pg >= 317 > 157. So
  p = (105A - r)/g with 1 <= r < g.
- **f = 1.** Here u = 1, so r = g + 157 > g, and p < floor((105A-1)/g). The relation (p+1) g = 105A - 157 is the
  identity with u = 1.

So, as in C16.4 Lemma T, a repeated block is the top prime of its cofactor, and its height is read off exactly.

**Lemma 2 (the 317 block as a one-parameter family).** Let Q = 317^e W with gcd(W, 317) = 1 and U = sigma(317^e).
Then Q solves the equation if and only if there is an integer r with

    r U = 105W + 157*317   and   32968 sigma(W) = 33180 W + r.

In that case r = 105W - 317 G(W), 1 <= r < G(W), 4 | r and W = 3 mod 4. Equivalently, I(W) = 8295/8242 + r/(32968W).
Here 8242 = 2 * 13 * 317, and I(W) exceeds 8295/8242 by about 105/(32968 U).

*Proof.*
- **Equivalence.** U * 316 = 317^(e+1) - 1. So 317 * 104 sigma(Q) = U(105 * 316 W + r) equals
  317(105 * 317^e W + 157) exactly when rU = 105W + 49769.
- **The extra facts.** The bounds on r are Lemma 1 at the 317 block. Since 8242 sigma(W) - 8295W = r/4 is an
  integer, 4 | r, and rU = 105W + 49769 with U odd then forces W = 3 mod 4.

So for each admissible e (4, 6, 10, 12, ...), the system is a single one-parameter family in r, just like the
fixed-E parametrisation of C16.6. Since W >= 631*947*953*967*971*977 > 5*10^17, r > 5*10^9 at e = 4. That is
already beyond any naive enumeration of r with factorisation.

## 2. Exact local menu

**(a) gcd(Q, sigma(Q)) = 1.** Any common prime divides 105Q + 157 - 105Q = 157, and 157 does not divide Q because
157 < 942 and 157 is neither 317 nor 631. So for every block p^f, sigma(p^f) has no prime factor dividing Q.

**(b) Residues of Q and sigma(Q).**
- **Mod 104.** Q = 51 mod 104, so Q = 3 mod 8 and Q = -1 mod 13. With j = (Q - 51)/104, sigma(Q) = 105j + 53. Hence
  sigma(Q) = 53 mod 105, that is, 2 mod 3, 3 mod 5 and 4 mod 7.
- **Mod 3.** Every prime that is 2 mod 3 has even exponent, so Q = 1 mod 3.
- **2-adic.** Q = 3 mod 4 forces 4 | sigma(Q). Exactly, Q + 1 = 52(2 sigma(Q) - 1)/105, so v_2(Q + 1) = 2.
  Then Q = 43 mod 64 if 8 | sigma(Q), and Q = 11 mod 64 if sigma(Q) = 4 mod 8.
- **Combined:** Q = 1195 mod 1248.

**(c) Exponent menu.** sigma(p^f) must be prime to 3, 5 and 7. Write o = ord_l(p) for l in {3, 5, 7}:
- if o = 1, then l does not divide f + 1;
- if o > 1, then o does not divide f + 1.

The product of all sigma(p^f) must be 2 mod 3, 3 mod 5 and 4 mod 7. In discrete logarithms, the sum over blocks of
log_2 sigma(p^f) is 3 mod 4 at l = 5, and the sum of log_3 sigma(p^f) is 4 mod 6 at l = 7.

Consequences:
- **Primes with exponent 1** are 1 mod 3, not 4 mod 5 and not 6 mod 7.
- **Mod-3 parity:** the number of blocks with p = 1 mod 3 and f = 1 mod 3 is odd. No block has p = 1 mod 3 and
  f = 2 mod 3.
- **317:** e is even and not 2 mod 3, so e = 0 or 4 mod 6 and e >= 4. This agrees with R372.
- **631**, which is 1 mod 105: f + 1 is prime to 105.

**(d) Rank.** Abundancy needs at least 7 distinct bases with 631, and at least 8 without (R372). This is unchanged
here.

## 3. Barrier: there is no congruence obstruction

> **CORRECTION (C16.8, 8 December, after the director's objection 213950450).** The Proposition below is **false as
> stated**. Its clause "any prescribed number of bases >= 7" together with arbitrarily small epsilon fails:
> - At rank 7 without 631, I(Q) < (317/316) * prod p/(p-1) over p = 947, 953, 967, 971, 977, 983. That bound is
>   about 1.98e-4 below 105/104 (director's exact computation).
> - At every fixed rank there is a positive non-effective gap (director 213950904 and 213950997; Kanold-type limit
>   decomposition).
>
> The error is in the proof sketch. Its last step needs a base B with I(B) within about epsilon of 105/104, and that
> already forces the rank to grow. The corrected statements, with complete proofs, are in section 5 below. The text
> of the original claim is kept unchanged for the record.

**Proposition.** For every modulus m and every epsilon > 0, there is a Q with the full R372 support (317^4 | Q, other
primes > 942, gcd(Q, 315) = 1) and any prescribed number of bases >= 7, such that:

    104 sigma(Q) = 105Q + 157 (mod m)   and   |I(Q) - 105/104| < epsilon.

*Proof sketch.*
- **One more prime.** For a base B and a new prime l, Q = Bl satisfies the congruence exactly when
  l c_B = 157 - 104 sigma(B) (mod m), where c_B = 104 sigma(B) - 105B. This is solvable in a unit l whenever both
  c_B and 157 - 104 sigma(B) are prime to m.
- **The small primes.** For the primes 2, 3, 5, 7, 13 and 157 this needs sigma(B) = 1 mod 3, sigma(B) not 0 or 3
  mod 5, sigma(B) not 0 or 4 mod 7, 13 not dividing B, and 157 not dividing sigma(B). B = 317^4 qualifies:
  sigma(317^4) is 1 mod 3, 1 mod 5 and 3 mod 7.
- **Other primes of m.** Insert auxiliary primes > 942 into B, chosen by the Chinese remainder theorem and Dirichlet's
  theorem, keeping these residue conditions. Choose B with I(B) < T just below the size that puts the matching l at
  the scale needed for |I(Bl) - T| < epsilon. The prime number theorem in progressions then supplies l in its class
  mod m inside that interval.

*Explicit witness* (`c16_7_checks.out`): m = 2^10 * 3^3 * 5^2 * 7^2 * 13^2 * 157 = 898640870400, B = 317^4,
l = 8137653448027 (prime). Then Q = 317^4 * l satisfies the congruence mod m, but not the equation (the size is
ignored here).

**Meaning.** Valuation and congruence arguments, even combined with any approximate abundancy information, cannot
exclude R372. An obstruction must use the exact archimedean equation jointly with the divisor structure. By Lemma 1
that means the divisibility g_B | 105B - 157 for the last prime, or Lemma 2's family in r. This is a **failed
approach**, recorded as such: I looked for a valuation or prime-divisor contradiction, and the Proposition shows none
exists at the level of congruences.

## 4. Controls

`ctrl_sieve.c` lists all 344 odd Q <= 2*10^8 with 0 < c = 104 sigma(Q) - 105Q <= 2000. 329 of them are prime to 105,
and none has c = 157. Up to three distinct primes occur, for example 31426301 = 283 * 293 * 379 with c = 315.

`c16_7_checks.py` replays on all of them, with c in place of 157:
- the identity u(105A - pg) = g + c on all 681 blocks;
- gcd(Q, sigma(Q)) | c;
- the rigidity statements on the 637 blocks with g >= 1 and pg > c.

The hypothesis pg > c matters: for p^2 with p = 11 and c = 1127, rigidity does not apply.

## Not claimed

- No solution of R372, and no exclusion of it.
- No exclusion of the rough subfamily either.
- The Proposition is a barrier to one method, not progress toward a contradiction.
- Lemmas 1 and 2 are elementary analogues of the last-prime-power lemma (C14, and Codex's seed analysis). The local
  facts overlap R372 where marked. Novelty against the literature is unchecked.
- Posca's ordered construction lane was not touched.

## 5. C16.8: corrected barrier statements (replaces the Proposition of section 3)

Notation: B is a base, T = 105/104, c_B = 104 sigma(B) - 105B and n_B = 157 - 104 sigma(B). For a prime l not
dividing B, the identity is

    104 sigma(Bl) - 105Bl - 157 = l c_B - n_B.

So Q = Bl satisfies the R372 congruence mod m exactly when l c_B = n_B (mod m).

**Proposition A (congruence only, rank 2 or 4; exact).**
1. Let K = 17 * 19 * 23 * 53 * 151 * 301237 * 398507873, the product of the prime factors of
   c_{317^4} = -6774633841 = -17 * 398507873 and n_{317^4} = -1053519473707 = -19 * 23 * 53 * 151 * 301237. For every
   m coprime to K there are infinitely many primes l > 942 with Q = 317^4 l satisfying
   104 sigma(Q) = 105Q + 157 (mod m).
2. For every m whatsoever, the same holds with Q = 317^4 g g' l for suitable primes g, g', l > 942.

*Proof.*
- **Part 1.** Both c_B and n_B are units mod m, so l = n_B / c_B (mod m) is a unit class. Dirichlet's theorem gives
  infinitely many primes in it.
- **Part 2: the requirements.** For B = 317^4 g g', we need c_B and n_B to be units mod every prime q | m. Writing
  s = sigma(B):
  - q = 2: automatic, since c_B and n_B are odd;
  - q = 3: s = 1 mod 3;
  - q = 5: s not 0 or 3 mod 5;
  - q = 7: s not 0 or 4 mod 7;
  - q = 13: automatic, since c_B = -B and n_B = 1 mod 13;
  - any other q: s not 105B/104 and not 157/104 mod q.
- **Part 2: choosing g and g'.** Take g = a and g' = a' mod q. Then s = sigma(317^4)(a+1)(a'+1) and
  B = 317^4 a a' (mod q).
  - For q = 3, take a = a' = 1; then s = 1 * 2 * 2 = 1.
  - For q = 5, take a = a' = 1; then s = 1 * 4 = 4.
  - For q = 7, take a = a' = 1; then s = 3 * 4 = 5.
  - For q >= 11, each bad condition is a curve with at most q - 1 points among the (q-1)^2 pairs of units, so a good
    pair exists.

  Combine the classes by the Chinese remainder theorem and apply Dirichlet's theorem for g and g', then for l.

*Replays.* `c16_7_checks.out`: Part 1 at m = 2^10 * 3^3 * 5^2 * 7^2 * 13^2 * 157 (coprime to K), with
l = 8137653448027. Proposition A ignores abundance: the witness has 104 sigma(Q) - 105Q < 0.

**Retraction B (fixed rank, near target).** For fixed rank, I(Q) cannot approach 105/104 arbitrarily closely under
the R372 support:
- the explicit gap above at rank 7 without 631;
- in general, the director's non-effective limit argument 213950997, checked here: the quantifiers and the
  valuation step on the exact rational limit are sound. The team's prior-art note cites Kanold (1988).

So section 3's "any prescribed number of bases >= 7" is withdrawn.

**Proposition C (unbounded rank: congruence and near target together).** For every modulus m and every epsilon > 0
there is Q with the full R372 support such that:
- 317^4 || Q, 631 does not divide Q, and every other prime of Q is > 942 with exponent 1;
- 104 sigma(Q) = 105Q + 157 (mod m);
- |I(Q) - 105/104| < epsilon.

Necessarily omega(Q) tends to infinity as epsilon tends to 0, by Retraction B.

*Proof.*
1. **Setup.** Let L = lcm(m, 2 * 3 * 5 * 7 * 13 * 157) and B_0 = 317^4, so I(B_0) < T.
2. **Greedy stage.** Use only primes p = 1 mod L with p > 942. Repeatedly adjoin the least such prime p, larger than
   all previous ones, with I(B)(1 + 1/p) < T. The reciprocals of these primes diverge, so the process never stops.
3. **The deficit goes to 0.** Let x = T/I(B) - 1 > 0; x never increases. Infinitely many primes of the class are
   rejected: otherwise every large prime of the class is adjoined, and since the reciprocals of the primes in a
   class diverge (Dirichlet), I(B) would pass T. When a prime r is rejected, I(B)(1 + 1/r) >= T, so x <= 1/r at
   that moment and afterwards. The rejected r are unbounded, so x tends to 0. (C16.8 revision: an earlier draft
   of this step bounded x by 1/p_prev - 1/p, which fails when p_prev was itself adjoined; this version needs only
   Dirichlet's divergence.)
4. **Stopping.** Stop after an **even** number n of greedy steps, once x < epsilon/3. One extra step is always
   available, so n can be made even. Now B_1 = B_0 (mod L) and sigma(B_1) = 2^n sigma(B_0) (mod L).
5. **Gadget.** Choose classes for two gadget primes g, g' mod L as in Proposition A(2). For q = 3, 5 and 7 the choice
   a = a' = 1 still works, because n is even: s is 1 mod 3; mod 5, 2^n is 1 or 4, so s = 4 or 1; mod 7, 2^n is
   1, 2 or 4, and a'' = 1 gives s = 3 * 2^n * 4, which avoids 0 and 4 in every case. Take g and g' larger than
   30/epsilon, so that together they move I by less than epsilon/10.
6. **Last prime.** Finally take a prime l > 30/epsilon in the class n_B/c_B mod m, where B = B_1 g g'.
7. **Conclusion.** I(Q) lies strictly between I(B_1) and I(B_1)(1 + epsilon/5), so |I(Q) - T| < epsilon. The
   congruence holds by the identity above. The support conditions hold by construction.

**Status.** Propositions A and C are complete proofs, using only Dirichlet's theorem (primes in a class exist, and
their reciprocals diverge). They give no effective bound on the rank in C. Together, A and C still give the intended methodological barrier. No argument that uses only congruences,
even combined with approximate abundance, can exclude R372 when the rank is unrestricted.

**First unbounded exact subcase.** I have not proved any. Every subcase defined only by congruences or by support is
consistent by Proposition C; for example, outside primes all of exponent 1 and 1 mod L. An exact obstruction has to
use the equation itself, through the last-prime divisibility g_B | 105B - 157, or through the r-family of Lemma 2.

## 6. Errata (C16.9, 8 December; director's comment 213956682)

Both corrections were raised by the director and are recorded here; the text of section 5 above is kept unchanged.
Replay: `c16_9_errata_check.py` / `.out`.

**E1. Proposition A(2), case q >= 11.** The sentence "each bad condition is a curve with at most q - 1 points among
the (q-1)^2 pairs of units" is false: a bad bilinear curve can contain a whole line of unit pairs. At q = 157 the two
bad conditions together hold on 465 unit pairs, more than q - 1 = 156. Corrected argument (the director's): fix
a = 1. For q >= 11, q != 13 (and q != 317, where B = 0 and the same two linear conditions apply), put U = 317^4 and
c = 2^(n+1) sigma(U), with n = 0 in A(2) and n the number of greedy steps in Proposition C. The disallowed values of
the unit a' are the roots of

    104c(1 + a') - 105Ua' = 0   and   157 - 104c(1 + a') = 0   (mod q).

Neither is identically zero mod q, because gcd(U, sigma(U)) = gcd(157, sigma(U)) = 1 (and q does not divide 105).
So at most two of the q - 1 >= 10 units are lost, and a good a' exists. Checked for every prime 11 <= q < 2000, q != 13:
never more than two units lost.

**E2. Proposition C, the "first unbounded exact subcase" paragraph.** The example "outside primes all of exponent 1
and 1 mod L" is **false in general**. Proposition C needs the two gadget primes and the last prime outside the class
1 mod L. Counterexample (the director's): m = 311. Here sigma(317^4) = 11 * 311 * 2961121, so if every exterior base
is 1 mod 311 then 104 sigma(Q) = 0 (mod 311), while 105 * 317^4 + 157 = 19 (mod 311). No Q of that shape satisfies
the congruence mod 311. This exception does not contradict Proposition C as stated, whose exterior is not
restricted to 1 mod L. (At m = 11 the same shape gives no obstruction, since 105 * 317^4 + 157 = 0 mod 11.)
