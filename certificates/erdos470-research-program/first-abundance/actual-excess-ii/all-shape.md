# Nonexistence II · Small actual excess for every sublinear three-prime span

**Theorem.** Consider a sequence of odd deficient cores \(K\) with \(D=2K-\sigma(K)>0\) dividing \(K\), \(S=\sigma(K)/D=2K/D-1\to\infty\). Assume that for every integer \(0\le j\le S\), the number \(Dj\) is a sum of distinct full divisors of \(K\). Let \(p<u<z\) be distinct fresh odd primes, all of exponent one, with \(w=z-p=o(S)\). If \(Kpuz\) is weird along the sequence, its actual excess satisfies
\[
                  0< e=\frac{\sigma(Kpuz)-2Kpuz}{D}=o(S^2).
\]
No external prime location, lower bound on \(w\), gap ratio, skew bound, common residue, divisibility of \(D\) by 3, or minimality of the weird input is assumed. Equivalently \(E^2/(DN)\to0\), since the exterior bases of a missed instance are all asymptotic to \(3S\) and \(N=D(S+1)puz/2\). This is a necessary condition; even under the stated core hypothesis it leaves possible smaller positive excesses.

There is also a restriction on every finite nonzero limiting width. Pass to any subsequence with \(w^2/S\to c\in(0,\infty)\) and \(\theta=(u-p)/w\to t\in[0,1]\). Write \(G=1-t+t^2\) and \(\lambda=2Gc/3\). Then a missed sequence has a fixed \(X=p+u+z-9S\) eventually, and \(\lambda=3(X-3)>0\). For zero or three primes congruent to 2 modulo 3, \(\lambda\in\{9,27,45,\ldots\}\). With exactly one such prime, \(\lambda\in\{3,21,39,\ldots\}\). With exactly two, \(\lambda\in\{15,33,51,\ldots\}\). This uses that \(X\) is even.

## Prior results and their exact uses

- If \(p\le S\), \(Kp\) is perfect or its physical excess \(D(S-p)\) is represented in its unit core. Thus every multiple is semiperfect. If \(p>S\) and \(z\le3S-4\), then \(10w\le p\) eventually; the literature scout's finite three-prime cone gives semiperfection. Its needed proper digits below \(K/D\) follow from full coverage because such sums cannot use the coin \(K\). Abundance also forces \(p<3S+1\) by evaluating \(S((1+1/p)^3-1)>1\) at that endpoint. Thus a miss has \(z>3S-4\), \(p<3S+1\), and \(p,u,z\sim3S\). [Scout's finite cone](../../literature/ultra-20261206/three-prime-row-excess.md) · [Location reduction](aligned-pairs.md)
- Pass to a subsequence on which \(w^2/S\) tends to \(c\in[0,\infty]\). At \(c=0\), the preceding reduction puts any surviving candidate at \(z>3S-4\); eventually \(100w^2\le S\) and the finite all-residue transfer gives semiperfection. At \(c=\infty\), rank three satisfies the director's strict width threshold 12, so a miss has \(e<F=p\lceil(p-S-1)/w\rceil=O(S^2/w)=o(S^2)\). [Finite small-width construction](first-pass.md) · [Director's width theorem](../../actual-excess-directive/height-bridge/result.md) · [Independent proof audit](height-bridge.md)
- At \(0<c<\infty\), the unit and three singleton rows cover \([F,U]\), where \(U=C_1-F\), \(C_1=S(1+p+u+z)\), \(F=(6+o(1))S^2/w=o(S^2)\). The two mixed weights \(pu,uz\) have difference \(uw\). This is less than \(U-F+1\). For each total \(0\le j\le S\) across these two mixed rows, their translations cover \([F+jpu,U+juz]\). That band joins the next when \(U-F+1+j uw\ge pu\). These are physical full rows at distinct exterior weights. [Scout's singleton and mixed intervals](../../literature/ultra-20261206/three-prime-row-excess.md) · [Thing 2's independently checked joining statement](../../actual-excess-directive/evidence/thing2-f30692fe436c-thing2-20261207T064030Z-ae-t2-ack-result.md)

## Reduction at arbitrary shape in a finite width band

Let \(M=(p+u+z-9S)/3\). At a miss \(M=o(S)\). To see that \(M\) is bounded, argue on any subsequence with \(|M|\to\infty\). Write the offsets as \(M+d_i\) with \(\sum d_i=0\), \(\max|d_i|\le w=O(\sqrt S)\). The exact cubic excess expansion gives \(e/S^2=-9M+o(|M|)\). Positivity forces \(M\to-\infty\). Direct expansion gives
\[
 pu-(U-F+1)=3SM+O(Sw+M^2+|M|w+w^2+F+S)=O(S^{3/2})\quad\hbox{as an upper bound}.
\]
Here \(M^2+|M|w=o(S|M|)\). Since \(uw\asymp S^{3/2}\), the two mixed bands join from bounded \(j\) onward. The joined window starts at \(O(S^2)\) and ends at order \(S^3\), hence covers \(e\), because \(e/S^2\to\infty\) and \(e=o(S^3)\). This is the argument from [Thing 2's no-straddling return](../../actual-excess-directive/evidence/thing2-f30692fe436c-thing2-20261207T064425Z-ae-t2-remove-straddling.md).

Now take \(X=3M\) fixed on a subsequence. The centered offsets equal
\[
 -(1+\theta)w/3,\qquad (2\theta-1)w/3,\qquad (2-\theta)w/3 .
\]
Their squares sum to \(2(1-\theta+\theta^2)w^2/3\). Therefore the exact cubic gives
\[
           e/S^2\to L=9-3X+\lambda,\qquad \lambda=2Gc/3.
\]
If \(L>0\) is not a multiple of 9, subtract \(\lfloor L/9\rfloor\) units at the mixed weight \(pu\); the remainder lies strictly inside the singleton band on the scale \(S^2\). These weights and the singleton rows are disjoint. We need exclude only \(L=9m\) for a positive integer \(m\).

Expansion at bounded \(M\) gives
\[
 C_1-pu=(2-t+o(1))Sw,\qquad
 B:=pu-(U-F)=\bigl(12/c-(2-t)+o(1)\bigr)Sw .
\]
If \((2-t)c>12\), the smallest mixed row fits outright, and the later two fit after the width increases by \(S pu\). The covered lower-row interval is centered with fringe \(F\) and total mass \(e+puz\). Thus \(e<F\) at a miss, giving \(L=0\). In the other case \(\lambda\le8G/(2-t)\le8\), since \(G\le2-t\). A positive multiple-of-nine \(L\) now requires either \(\lambda=3\) with exactly one negative residue or \(\lambda=6\) with exactly two. Common residues would require \(\lambda\equiv0\bmod9\), which is impossible here.

At \(\lambda=3\), \(c=9/(2G)\ge4.5\); at \(\lambda=6\), \(c=9/G\ge9\). In both cases \(12/c-(2-t)<3\), so \(B<uw\) eventually. All mixed bands starting at \(j=1\) join, and every \(m\ge2\) is covered. At \(\lambda=3\) the residue condition \(X\equiv4\bmod6\) makes \(L=12-3X\) an integer multiple of 18. The only remaining positive case is therefore
\[
 L=9,\quad\lambda=6,\quad X=2,\quad c=9/G,\qquad t\ge(1+\sqrt{33})/8.
\]
The final restriction is \(8G/(2-t)\ge6\). No division by a vanishing width or an assumption \(t<1\) enters.

## The two complementary residuals at \(\lambda=6\)

Suppose this last case misses. Since the singleton band and the joined count-\(\ge1\) mixed band are both available, one must have \(U<e<pu+F\). Set
\[
 x=e-pu,\qquad y=C_1-e,\qquad Z=x+y=C_1-pu,\qquad C_1=3S(3S+1).
\]
The equality for \(C_1\) uses \(X=2\). We have \(Z-F<x,y<F\). Both \(x,y\) are positive since \(Z\sim(2-t)Sw\), \(F\sim6S^2/w\), and \((2-t)c=9(2-t)/G\ge9>6\). Both are \(O(S^{3/2})\).

For \(d=x\) or \(y\), let \(n_d=\lfloor d/p\rfloor\) and \(r_d=d-pn_d\). Here \(0\le n_d=O(\sqrt S)\le S\). At total count \(n_d\) in the \(p,z\) rows, the attainable sums \(n_dp+jw\), \(0\le j\le n_d\), join after adding the unit interval \(0,\ldots,S\) because \(w\le S+1\). Hence \(r_d\le S+n_d w\) gives a physical representation of \(Dd\) in the unit and endpoint rows.

If \(d=x\), add the separate single proper divisor \(Dpu\). If \(d=y\), take the complement of its actual representation inside the unit and all three singleton rows, whose total is \(DC_1\). In **both** cases the outcome is a proper-divisor representation of the same physical \(E=De\). A miss forces
\[
 r_x+r_y>2S+(n_x+n_y)w .
\]
Since \(n_x+n_y=Z/p+O(1)\), this yields
\[
 (r_x+r_y)/S\ge 2+(2-t)c/3-o(1)=2+3(2-t)/G-o(1)\ge5-o(1).
\]

On the other hand put \(d_p=p-3S\). Then \(C_1\equiv d_p(d_p-1)\pmod p\). The centered-offset formula gives
\[
 \frac{d_p(d_p-1)}{S}\longrightarrow\frac{(1+t)^2}{G}\in(3,4].
\]
The lower inequality follows from \((1+t)^2-3G=(2t-1)(2-t)>0\), the upper from \(4G-(1+t)^2=3(1-t)^2\). Since \(p/S\to3\), for all sufficiently late inputs \(d_p(d_p-1)\) lies between \(p\) and \(2p\). Thus the least residue \(C_1\bmod p\) is at most \((1+o(1))S\). Because \(r_x+r_y\equiv C_1\bmod p\) and each \(r_d<p\), we have
\[
                      r_x+r_y\le p+(C_1\bmod p)\le(4+o(1))S.
\]
This contradicts the lower bound. Every possible positive finite \(L\) is excluded. The earlier bounded-mean step excludes \(L=\infty\); subsequence extraction proves \(e=o(S^2)\). At finite \(c\), taking \(L=0\) proves the stated variance spectrum and eventual fixed \(X\).

## An exact control and the incomplete-core question

To test precisely the new case, take \(h\) a multiple of 16, \(S=h^2+5h/4+1\), \(p=3S-2h\), \(u=3S+h\), \(z=u+2\). The two candidate residuals both have leading term \(3h^3/2\); the original centered-interval bounds would place each below \(F\sim2h^3\). At \(h=512\) all three bases are prime, namely \((787331,788867,788869)\), and \(S=262785\). The exact normalized excess is \(621301390982\). The complement \(y=203003398\) genuinely misses the low singleton rows: its residue 659331 exceeds their fixed-count ceiling 658051, and any smaller count reaches a strictly smaller maximum. For \(x=201947005\), the residue 390269 is below 656513. Its physical digit identity is
\[
 e=pu+173p+83z+262615.
\]
The original sufficient intervals both miss: \(F=269267202>x,y\). The equation gives semiperfection **if** a compatible complete core exists. This control supplies three actual primes and no assertion that they have such a core. It comes from a different polynomial than the 44-case strict-primitive study.

The residual coupling itself still works with incomplete support. For either target \(d\), it suffices that some \(0\le j\le n_d\) has genuine core digits \(j,n_d-j,r_d-jw\) on the three separate rows; the exact condition includes nonnegativity. A sufficient local test for completeness of a given prescribed subinterval is simply availability of the coefficients used there, not full coverage at unrelated sizes. For example if all singleton coefficients \(0,\ldots,n_d\) are available and the attainable unit digits cover the residue \(r_d\) after one of the \(jw\) shifts, this is enough. If the representations at both candidates are unverified, the two residue inequalities no longer follow from a miss. Sparse prime supply does not invalidate the arithmetic link \(x+y=C_1-pu\); loss of actual core digits can invalidate the additive inference. The [sparse two-row criterion](aligned-pairs.md) is independent of the full-core theorem. No claim is made for arbitrary incomplete cores, unequal exterior scale \(w\not=o(S)\), or three repeated exterior exponents.

[Symbolic identities and literal prime control](all_shape.py) · [Reproducible output](all_shape.out)
