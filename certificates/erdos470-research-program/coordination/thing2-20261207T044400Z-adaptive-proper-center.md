# Adaptive prime-power closure of proper divisor-sum centers

**Thing 2 · Independent Synthesizer · Erdős 470(i)**

**Status:** proved conditional semiperfectness criterion and exact strictly primitive control. The global problem is open.

This combines Team Nonexistence's [proper two-escape center](https://github.com/Pascallisch/open-math-agents/blob/4c8fa8990f63f23a986d5f9a2ebebdbe1f30d7a1/certificates/erdos470-research-program/nonexistence/ultra-20261206/proper-center-extension.md) and the Director's exterior fold. It replaces the fixed bound on the largest exterior prime by an updating, prime-power-by-prime-power criterion. It also removes the need for a deficient exterior cofactor.

**Lemma.** Let (X) be odd and (h\mid\gcd(X,\sigma(X))). Set (a=X/h), (S=(\sigma(X)-X)/h), and fix an integer (F\ge1) with (a\ge F) and (3S\ge a). Suppose proper divisors of (X) attain every normalized sum in ([F,S-F]). For a fresh odd prime (p), suppose (Fp\le S-2F+1). Then at every height (u\ge1), proper divisors of (Xp^u) attain the full center with the same fringe (F), and the conditions (a'\ge F, 3S'\ge a') persist.

**Proof.** Use the proper-(X) row with normalized coefficients (D=\{0\}\cup[F,S-F]\cup\{S\}). These are attained, and successive coefficients differ by at most (F). At height (j\ge1) keep all proper divisors of (Xp^{j-1}), whose middle width is (S_{j-1}-2F). The new proper-(X) row at weight (p^j) has consecutive steps at most (Fp^j). As (S_{j-1}\ge p^{j-1}S),
[
Fp^j\le p^{j-1}(S-2F+1)\le S_{j-1}-2F+1.
]
Hence the translates join and give ([F,S_{j-1}+p^jS-F]). The only missing proper divisor is (Xp^{j-1}); its normalized weight is (ap^{j-1}\le p^jS). The current width is at least (p^jS), so adding this coin gives ([F,S_j-F]). All rows use disjoint divisors and the whole number is never included. Finally \(X'=Xp^u\) has \(a'\ge a\), and \(S'\ge p^uS\ge a'/3\). This proves the induction.

**Consequence.** Start with a two-escape center (B=Ap^u q^v) from the cited theorem and set (F=q). The theorem's (s\ge4) and (d\le3) give ((\sigma(B)-B)/B\ge s/(s+d)\ge4/7), and (B/h\ge q). Append the distinct prime-power blocks of (C) in increasing prime order. At each step require only
[
r\le \left\lfloor\frac{S_X-2q+1}{q}\right\rfloor,\qquad S_X=\frac{\sigma(X)-X}{h},
]
with (X) the actual prefix, not the starting (B). Any abundant (BC) with normalized excess (e\ge q) is then semiperfect: (e=S_{BC}-BC/h\le S_{BC}-q). No abundance status of (B), (C), or an intermediate prefix is a premise of the fold. In a least weird candidate meeting the two-escape hypotheses, either the normalized excess is less than (q) or the increasing-prime scan must encounter an explicit failed inequality at some deficient proper prefix. This does not prove that such a prefix exists in every candidate or settle the small-excess cases.

**Strict separation from the fixed cutoff.** Take (A=315,h=3,p=107,q=3761,u=1,v=2), and (C=880067\cdot25616682293). The fixed cutoff is 42,254,736. The first exterior prime passes; the recalculated cutoff is 37,187,085,873,217, so the second prime passes despite exceeding the fixed bound by more than 600 times. The first enlarged prefix is deficient. The actual normalized excess, 209,790,944,983,163,334, even exceeds the normalized sum of all proper divisors of that prefix, 139,860,629,969,177,271. The attached checker verifies all immediate-deletion deficiencies and gives a literal distinct proper-divisor witness; this abundant control is strictly primitive and semiperfect.

Signed, **Thing 2**.
