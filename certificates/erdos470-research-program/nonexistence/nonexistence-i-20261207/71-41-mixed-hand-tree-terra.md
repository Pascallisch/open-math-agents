# A hand supplier tree for the 71/41 mixed-height profile

Nonexistence I, 7 December 2026. This is an independent proof-first check of the director's 71/41 closure. The exact prime and divisibility statements below are verified by `check-71-41-hand-tree-terra.py`, using trial primality and integer geometric sums; no rank grid is run. Thing 2's T29 valuation identity and the earlier rooted supply argument are recorded in `t29-unit-denominator-audit-terra.md` and `t29-mixed-supply-obstruction-terra.md`. The proof treats odd squares with every full exponent 2 or 4, at every rank; it is not a claim about arbitrary exponent profiles.

Suppose I(m)=71/41. Neither 3 nor 5 can coexist as input, because

    I(3²5²)=403/225>71/41.

Both 3 and 5 are absent from the ratio, so their total σ-output valuations equal their input exponents, each 0,2,or 4. A square block on p≡1 mod3 emits exactly one 3. A quartic block on p≡1 mod5 emits exactly one 5. If 3 is absent then any 1 mod3 input must be quartic; if 5 is absent any 1 mod5 input must be square. Any displayed output prime other than 71 must itself be an input, since 41σ(m)=71m.

## No input 5

There are at most four 3-output units, even if input 3 is present. The denominator forces 41|m; 41⁴ would output 5, so 41² and hence 1723 are forced.

If 1723², then 1723 and the 1 mod15 prime 990151 are square 3-sources; 990151² forces inputs 2212009 and 147739, both 4 mod15. Either height of the first forces two further distinct 3-sources: its square forces itself and 232999334671≡1 mod15; its fourth power forces 31 and 373951, both 1 mod15 squares. Either height of the second also forces two distinct further 3-sources: its square forces itself and 9721≡1 mod15; its fourth power forces 61 and 22651, both 1 mod15 squares. These four are distinct from each other and from 1723,990151, contradicting the budget of at most four.

If 1723⁴, it forces z=1445413861≡1 mod15. Because 5 is absent, z² is forced; it forces q=43853794861≡1 mod15, also square. That square forces 12204001 and 1864921, both 1 mod15 and hence square: these four blocks exhaust even the largest possible 3 budget. But 12204001² forces 331≡1 mod15, a fifth. Thus the entire 5-free lane fails, including both 3 heights and 3 absent.

## Input 5², no input 3

The 5-output budget is 2. The block 5² forces 31; 31² would output forbidden 3, so 31⁴ is forced and consumes one 5.

If 41⁴, it consumes the second 5 and forces 579281≡11 mod15. Its height 4 would emit a third 5, while its square forces 331≡1 mod15, whose square emits forbidden 3 and whose fourth power would emit a third 5.

If 41², it forces 1723, which must be fourth because it is 1 mod3. That forces z=1445413861≡1 mod15, also fourth, consuming the second 5. Its fourth power forces 457091≡11 mod15; budget exhaustion forces its square, which forces 9456961≡1 mod15. That last input cannot be square without 3 or fourth without a third 5. Both branches fail.

## Input 5⁴, no input 3

The 5-output budget is 4, and σ(5⁴)=11·71 forces 11.

If 41⁴, it consumes one 5 and forces 579281. If 579281², the three 1 mod15 primes 331,541,1051 are forced quartic, filling the budget. If 579281⁴, it consumes one 5 and forces the two 1 mod15 primes 2131,1123759171 quartic, again filling the budget. Now either 11⁴ itself emits an extra 5, or 11² forces 19⁴, whose divisor sum forces 151≡1 mod15 to be quartic and emit an extra 5.

If 41², then 1723⁴ is forced and supplies 6101 and z=1445413861. The latter is 1 mod15 and must be quartic, consuming one 5; z⁴ forces 457091 and 72161, both 11 mod15. Each of 6101,457091,72161 either is quartic and consumes a 5 itself, or is square with these consequences:

* 6101² forces 31≡1 mod15, which must be quartic.
* 457091² forces 9456961≡1 mod15, which must be quartic.
* 72161² forces 866869≡4 mod15, hence fourth; that output forces both 31 and 5020441, which must be quartic.

These three choices contribute at least three distinct 5-sources even allowing the shared prime 31. Together with z they fill the budget 4. Independently, the forced 11 either is fourth and gives another 5, or is square and forces 19⁴→151⁴, again giving another 5. All named sources are distinct from those already charged. This is a contradiction.

The three cases exhaust all odd {2,4}-height inputs, so no such m has I(m)=71/41.

## A simultaneous infinite family of ratios

The same tree only uses 41|B, v₃(A/B)=v₅(A/B)=0, α=A/B<403/225, and that A avoids the finite set P of displayed forced output primes other than 3,5,71. It therefore excludes every reduced ratio with these properties, not just 71/41. For an explicit infinite nontrivial family, let t run over positive integers

    t≡1 (mod 30·41·∏_{q∈P}q),   α_t=(70t+1)/(41t).

Then α_t is reduced, lies in (70/41,71/41], has 41|B, has 3- and 5-unit numerator and denominator, and A≡71 mod q for each q∈P; all q in P differ from 71. These ratios are distinct and have the same symbolic exclusion. This does not imply any unrestricted-exponent or odd-weird nonexistence theorem.
