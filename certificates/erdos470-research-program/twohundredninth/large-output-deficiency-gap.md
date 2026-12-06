# A uniform gap below abundance demotes three even blocks to a bounded prime-base problem

Write \(I(H)=\sigma(H)/H\), and call the odd prime divisors of \(\sigma(H)\) its odd outputs. An even block is an exact input prime power with positive even exponent.

**Gap.** Let \(H\) be odd with no semiperfect divisor, at most two even blocks, and at most two odd outputs, all greater than 313. Then \(I(H)\le15999/8000=2(1-1/16000)\). If none of \(3,7,31,127\) occurs with an odd exponent greater than one, the sharper bound \(I(H)\le9999/5000=2(1-1/10000)\) holds.

**Consequences.** If an odd weird \(N\) has exactly two odd outputs \(\ell_1<\ell_2\), both greater than 313, list the even-block bases \(p_1<\cdots<p_t\). Then
\[
 t\ge3,\qquad \prod_{j=3}^t(1-1/p_j)<1-1/16000,
 \qquad \sum_{j=3}^t1/p_j>1/16000.
\]
In particular \(p_3<16000(t-2)\). If \(t=3\), all three bases are at most 15991. In the non-elevated case they are at most 9973. Their exponents are not bounded by this argument. Furthermore at least one even block uses both odd outputs, and necessarily either \(\ell_1\le7995\) (at most 4986 in the non-elevated case) with \(\ell_1\mid\ell_2-1\), or the gcd of the decremented odd outputs has an odd prime factor. The result does not assume primitivity or a bound on the total number of input primes.

## Envelope

Use the [two-output signed repunit result](../twohundredeighth/two-large-outputs-no-gcd.md). In the odd-exponent part, the small Mersenne inputs \(3,7,31,127\) are singleton, apart from at most one elevation controlled by its two signed prime repunits. In the zero- or one-output cases there is no such elevation, since the two distinct orders \(q,2q\) of an elevation would require two distinct odd outputs.

In the non-elevated case, sharpen the existing reciprocal tail estimate as follows. Isolate the possible exponents 13, 17, 19 in the large Mersenne tail. All other allowed exponents are odd integers at least 21. Thus
\[
 T_M' = \sum_{a\in\{13,17,19\}} \frac1{2^a-2}+\frac4{3(2^{21}-2)}.
\]
For a non-Mersenne odd-exponent prime \(p\), write \(p+1=2^a d\) with \(d=\ell_1^b\ell_2^c>1\). As \(p>3\) and \(3\nmid d\), exactly one parity of \(a\ge1\) can avoid \(p\equiv0\pmod 3\). Its sum of \(2^{-a}\) is at most \(2/3\). Accordingly the old bound for \(T_N\) in the [rational envelope](../twohundredseventh/two-output-coprime-even.md) is multiplied by \(2/3\). This uses a necessary condition on genuine prime bases, not an estimate on the density of primes. The estimate is monotone in the respective lower bounds \(L,R\) on the outputs, with the smaller of \(L,R\) used in the denominator correction.

For zero or one odd output, the old bound already gives
\[
 I\(H\)\le \frac{\prod_{v\in\{3,7,31,127\}}(1+1/v)}
 {1-4/[3(2^{13}-2)]-317/316^2}
 \frac54\frac{100003}{100002}<1.989.
\]
Indeed every even block is pure for the one-output case, with prime successor. The [published prime-repunit facts used in the sole-output proof](../twohundredsecond/duet-repunit-corrected.md) show that two distinct even bases at most \(10^5\) cannot give the same output prime. Thus one overlay is at most \(5/4\) and the other, if present, is at most \(100003/100002\). With no odd outputs there are no even blocks, so the same bound is valid.

## Two outputs without elevation

The [exact audit](gap-no-elevation-sharp.py) uses the sharpened envelope above. With at most one even block, or with exactly two but no even base 5, the index is already below the target. With even base 5, the wider odd output is at least 19531 by the [previous finite order certificate](../twohundredeighth/base5-small-output.py). The index compares with the target only for a finite set of second even bases. The code takes all inclusion-minimal singleton masks whose *saturated* upper comparison exceeds \(9999/5000\). An actual \(H\) with such a budget contains a checked semiperfect divisor, or belongs to a remaining mask with a finite lower-output cutoff. Floors on the actual exponents come from the unrestricted valid implication that an earlier even exponent cannot equal the actual one if its repunit is too small or contains a forbidden small odd factor.

For each remaining mask, every prime lower output below the cutoff is considered. An odd successor \(n\) is prime or a prime square, by its distinct primitive orders. The lower output \(\ell\) cannot ramify in either even block, since the two bases are smaller than \(\ell\), and neither equals it. If a block uses \(\ell\), its order \(d=\operatorname{ord}_{\ell}(p)\) is positive odd and either the full length \(n\), or a prime with \(n=d^2\). In the latter case the two required primitive orders force \(R_d(p)\) to be pure at \(\ell\); the small-base positive Nagell–Ljunggren result gives \(R_d(p)=\ell\) itself. The audit allows the square in exactly that case. It removes small forbidden divisors and strips the precise \(\ell\)-power. If neither block uses \(\ell\), the same small-base repunit theorem and Goormaghtigh exclude their collision at the other output. If both use \(\ell\) with nontrivial residues, the residues must be powers of the same other prime, for which complete stripping by their gcd is a necessary condition. If only one uses \(\ell\) and has nontrivial residue, the residue must be divisible by the other block's pure repunit. The exact divisibility loop allows composite positive repunit divisors as a relaxation. It visits all possible prime lengths whose repunit is no larger than the residue. Finally if either block has no residual factor after stripping \(\ell\), it is pure there, and the audit accounts for the pure/pure and pure/mixed cases separately.

## Two outputs with a small Mersenne elevation

The earlier singleton replacement and ordered-repunit computations remain valid with the sharpened geometric tail. The [literal exact check](gap-elevated.py) uses \(15999/8000\). For zero or one even block the exact inequality is already strong enough after excluding the previously certified semiperfect divisors \(3^6 5^6 7\) and \(3\cdot5^6 7^4\cdot31\). For two even blocks, \(3^{13}\) has the known fixed outputs 547, 1093. An old order check rules out all even bases below 354 in that case. The sharpened envelope even at 353 for both bases is below the target.

For an elevation at 3 with successor \(2q\) other than 14, we may start at \(q=13\) because the two signed \(q=11\) repunits are composite. For \(7,31,127\), we use respectively \(q\ge7,5,13\) (the last follows by factors \(11,7,23\) in forbidden signed repunits at \(q=5,7,11\)). The sharper tail decreases as either repunit floor increases. For each elevation first use the [same anchored bound on one even block](../twohundredeighth/two-large-outputs-no-gcd.md) to get an upper coefficient \(U<15999/8000\) before multiplying in the larger even base. This bounds both bases by \(C/(C-U)\). For all pairs in the resulting finite ranges, the exact replay enumerates the inclusion-minimal singleton masks with saturated upper bound above \(C\). It verifies every one of their literal semiperfect cores or containing anchors by distinct proper divisors. Counts for \(3,7,31,127\) are respectively 34, 17, 27 and 26. This proves the gap at the stated cutoff, without a maximum on the true exponents.

## Inheritance and consequence

Remove all even blocks of \(N\) except the two smallest bases and call the result \(H\). Every divisor sum for an exact remaining block is unchanged; consequently \(\sigma(H)\mid\sigma(N)\). A semiperfect divisor of \(H\) would also make its multiple \(N\) semiperfect by scaling its divisor representation, so the uniform gap applies even if the output support shrinks. The older two-even theorem or the gap implies \(t\ge3\). Saturating the removed factors gives \(2<I(N)<(15999/8000)\prod_{j\ge3}(1-1/p_j)^{-1}\). The product exceeds or equals \(1-\sum_{j\ge3}1/p_j\) by induction, proving both inequalities. If the original input is not elevated, neither is the retained part, and the same proof uses 1/10000 in place of 1/16000.

For \(t=3\) there are three even bases below \(10^5\) and at most two output primes. If all three blocks were pure, the small-base Goormaghtigh theorem would forbid any two from sharing a prime output. Thus at least one is mixed. For a prime successor it either has both primitive outputs, so an odd prime divides both decremented outputs, or the nonprimitive output is \(\ell_1\), equal to that successor, and its base is \(1\bmod\ell_1\). The even parity of this base minus one gives \(2\ell_1+1\le15991\) (or 9973 with no elevation), while its primitive partner is \(1\bmod\ell_1\). For a squared prime successor the primitive orders \(q,q^2\) are both present, giving common odd factor \(q\). These statements allow both alternatives to hold. They do not exclude all three-even inputs.

## Evidence and credit

The director obtained the mod-3 tail improvement, both sharp thresholds, the finite-order extension and the deletion corollary. Team Existence independently enumerated the 31 non-elevated masks and checked the new tail and case logic. Its separate weaker-envelope proof closed the p=173 edge at all heights. Team Nonexistence independently extended the previous exact rational check to the weaker uniform cutoff 99999/50000, including the q=11 elevated-3 obstruction and all enlarged residual orders. That check reused pinned helpers. The new 2,151-cell sharp compatibility pass was run by the director. Both sharp replays are preserved, with 25 literal witnesses and 2,151 order cells over six residual masks (second even bases 61, 67, 113, 131, 137, 139). External referee review is outstanding. No result here verifies an odd weird witness or proves general nonexistence.
