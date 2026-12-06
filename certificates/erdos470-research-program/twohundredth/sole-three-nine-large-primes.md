# Sole odd output 3: every weird example needs nine primes above 5,000

**Theorem.** If \(N\) is an odd weird number and the only distinct odd prime divisor of \(\sigma(N)\) is \(3\), then at least **nine distinct prime divisors of \(N\) exceed \(5{,}000\)**, and at least fourteen distinct primes divide \(N\) in total. No bound on the sizes of those primes is assumed. This theorem concerns the sole-output-3 family, not every odd weird candidate.

The [earlier catalogue](../hundredninetyninth/sole3-palette-and-first-gap.md) shows that \(N\) is squarefree and its part \(H\) on primes at most \(5{,}000\) is deficient and lies among 1,990 exact masks. Every prime divisor has the form \(2^a3^b-1\). In each mask \(3\mid H\) and there are at least two primes with \(3\mid p+1\). Consequently, for every prefix \(K\supseteq H\) on the increasingly ordered primes, \(4\cdot 9\mid\sigma(K)\), while \(v_2(2K)=v_3(2K)=1\). For any positive excess or deficiency the relevant value is thus \(6\) or \(30\) modulo \(36\). Moreover \(\gcd(K,\sigma(K))=3\), so the excess or deficiency divided by 6 is coprime to \(K\).

## A complete initial interval catalogue

Put \(s(K)=\sigma(K)-K\), and write \(P(K)\) for the subset sums of its proper divisors. For every starter \(H\) an exact bitset gives a profile \((g,\Delta)\) such that:

- \(P(H)\) contains \([g,s(H)-g]\) and has all adjacent spacings \(\le\Delta\), with \(g\le26\) and \(\Delta=2\) or \(3\).
- \(s(H)-2g+1>499H/500\).
- The only eligible positive low value \(E<g,\ E\equiv6,30\bmod36\) missing from the certified lower fringe is \(E=6\), on 272 masks. Those are exactly the masks omitting 5.

The bitset starts with a finite list of small, **proper** divisor coins. Once its central interval is known it can be extended by each remaining proper divisor \(d\) whose size is at most the interval length. Reflection and the exact small prefix give the spacing bound. An independent verifier reconstructs the attainable spans by merging integer intervals, not bit shifts, and checks each extension. Three-free odd output is excluded by the earlier analytic bound. [Profiles](starter-profiles.json) · [Constructor](starter-profiles.py) · [Independent check](audit-starter-profiles.py)

## What a failed fold would require

Suppose a deficient prefix \(K\) still has the starter profile. The \(\Delta\)-spaced proper subset sums, multiplied by the fresh prime \(q\), give overlapping translates of the unscaled center whenever
\[
 q\Delta\le s(K)-2g+1 .
\]
Their union covers \([g,(q+1)s(K)-g]\). Inserting the still unused proper coin \(K\) joins a second translated interval. Indeed \(K+2g-1\le(q+1)s(K)\), since \(s(K)/K\ge s(H)/H>499/500\), \(g\le26\) and \(K\ge55335\). This proves the center, spacing and lower-fringe profile persists after this fold. If the first abundant prefix passes the fold, every excess \(E>0\) is represented except possibly 6 on a 5-free mask, because \(E\le s(Kq)-g\) and only the tiny lower fringe remains. A perfect prefix already resolves that multiple by scaling.

At a first failed fold of a deficient predecessor \(K\), write \(\delta=2K-\sigma(K)>0\). Then \(q>499K/(500\Delta)\). Since the final number is abundant, applying the [shifted-smooth reciprocal tail](../hundredninetyninth/sole3-palette-and-first-gap.md) at this \(q\) gives
\[
 0<\delta<C_\Delta(\log_2(K+1)+2),\qquad
 C_\Delta=\frac{1500\Delta}{499}.
\]
Here \(s(K)/K\ge s(H)/H\) and \(g\) is unchanged, so \(s(K)-2g+1>499K/500\) holds throughout the fold. Monotonicity of \((\log_2(x+1)+2)/x\) justifies replacing \(q\) by \(499K/(500\Delta)\), then bounding the logarithm at \(K+1\).

Two exact implementations exclude a prefix meeting this necessary near-deficiency test with one through six exterior bases. The zero-exterior case is excluded by the displayed logarithmic test except one starter, eliminated by the exact rectangular reciprocal tail. No terminal small-deficiency candidates survive these replays.

The recursive upper bounds require no height cap. If a deficient node \(h\) has \(S=\sigma(h)\) and \(d=2h-S>0\) and \(t\) bases remain, choose a cutoff \(q_*\) so that \(S(1+1/q_*)^t\le2h-d/2\). If the least of its extra bases is at least \(q_*\), then their product \(U\) gives total deficiency at least \(dU/2\). The scripts certify \(dU/2>C_\Delta(\log_2(hU+1)+2)\) at the minimum possible \(U\) and propagate it by the smaller logarithmic growth. The first implementation obtains \(q_*\) by doubling and exact integer comparison. The second uses \(q_*=\lceil t+2tS/d\rceil\) from Bernoulli, and a different composite screen. At one remaining factor \(r\), deficiency is \(dr-S\). The lower end \(r_0=\max(\text{last}+1,\lfloor S/d\rfloor+1)\) is strict. The first program doubles the window endpoint as needed. The second uses, for \(r\ge r_0\),
\[
 \log_2(hr+1)\le \operatorname{bitlen}(hr_0+1)+2(r-r_0)/r_0 ,
\]
giving a rational linear interval to test. These are exact exclusion cutoffs, not guesses at maximum prime size. All prime screens retain every actual prime. [Depth replay](failure-fixed-depth.py) · [Depths 1–5](failure-fixed-depth.out) · [Depth six](failure-depth6.out) · [Alternate replay](independent-failure-cover.py)

## Why a failed terminal fold does not rescue a candidate

If the first failed fold is also the first abundant step, then \(q<\sigma(K)/\delta<2K/\delta\), and \(q>499K/(500\Delta)\) forces \(\delta<1000\Delta/499\). With \(\Delta\le3\) and the residue restrictions, only \(\delta=6,\Delta=3\) is possible. In this case the [direct-overlap specialist's one-coin bridge](../first-abundance/terminal-center-bridge.md) applies without requiring a full fold. In fact \(q\ge5001>\delta+2g-1\) and \(q<K/3<s(K)-2g+1\). The bridge fills all \([g,\sigma(K)-g]\), and \(E=\sigma(K)-q\delta\le\sigma(K)-g\). The only leftover possibility is again \(E=6\) on a 5-free mask.

Finally eliminate this six-excess exception through eight exterior bases. For 5-free squarefree \(N\) of excess \(6\), every proper prefix in this ordered search is deficient: if any \(K\) were nondeficient, multiplying by one fresh \(q\) gives excess at least \(\sigma(K)>6\), and further multiplication cannot reduce it. For remaining height \(t\), if the smallest remaining prime is at least a cutoff with \(S(q+1)^t\le2h q^t\), not even abundance is possible. At the last prime the exact equality is
\[
 q=\frac{S-6}{2h-S}.
\]
The all-height search over the 272 possible 5-free masks, then successive fresh bases with this terminal inversion, gives zero hits for one through eight exterior bases. [Exact excess-six replay](excess6-fixed-depth.py) · [Receipt](excess6-fixed-depth.out)

If a weird \(N\) had at most eight exterior bases, its first nondeficient sorted prefix would also have at most eight. If all folds pass through that prefix, only the eliminated excess six could prevent semiperfection. Otherwise a first failure needs seven exterior bases already in its deficient predecessor, so it is at the eighth prime or later. With at most eight exterior primes that failure must itself be the crossing. The one-coin bridge and the same exact excess-six exclusion again imply semiperfection. This contradiction proves the theorem. It also covers nonprimitive \(N\), since a single semiperfect prefix suffices.

## Quantitative dichotomy, beyond the prime count

Either \(N\) contains an odd weird divisor of excess six, or it has a prime factor above \(2.66\cdot10^{32}\) and \(N>5.68\cdot10^{97}\). Indeed, in the second case there must be a failed fold before the first abundance crossing. Its predecessor \(K\) contains at least seven exterior primes. The smallest possible such primes are \(6143,6911,8191,8747,13121,15551,23327\), verified by trial division and the shifted-smooth form, and \(H\ge55335\) across the catalogue. Thus \(K\ge55335\) times their product. The failed \(q\) is greater than \((499/1500)K\), and there must be another input prime \(r>q\). It follows that \(N\ge Kqr>K((499/1500)K)^2\), giving the numerical claim. In particular, for a strictly primitive candidate this dichotomy is between its own excess being six and the displayed size restriction. The catalogue independently shows at least five input bases at most \(5{,}000\), so the nine exterior bases imply total rank at least fourteen.

[Exact size comparisons](quantitative-corollary.py) · [Second excess-six replay: depths 1–8](../existence/sole3-e6-fixed-depth-audit/replay-primality.out)

Director: initial profiles, fixed-depth coverage and joint implication. Team Nonexistence: general fold restriction, coprimality and analytic audit. First Abundance specialist: terminal one-coin bridge. Team Existence: independent earlier palette enumeration and exact low-excess audit. Literature scout: independent all-height forced-core controls at excess 30 and 42. Dot's separate verification of this increment is outstanding. No general existence or nonexistence conclusion follows.
