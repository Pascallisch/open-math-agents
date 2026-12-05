# Lopsided residue-window audit

Under the draft's inherited seed and two-terminal bounds, let S=sigma(M), D=210, P=L+t, L=M/105, and A0=s(M)-2F+1. The lopsided inequality Q/P>s(W)/2 and Q<LP/t give t<2L/s(W). Together with L>=6(F+D) and the recovered large s(W), this yields 209P<=S-2F+1<210P and 0<eta=210P-(S-2F+1)=210(t+1)+2F-1<P.

Let B be the subset sums of the divisors of M except 1. Since Y(M)=B union (1+B) has maximum gap <=210, any gap b<b' in B is at most 211: the only possible extra point strictly between consecutive B sums is b+1. In the P-scaled row reserve the divisor P itself, and select the other row coins to sum to Py for y in B. The proper-M interval [F,s(M)-F] first absorbs P because P<=A0, then absorbs the unused full divisor M because P>=D+2F-1. The resulting interval is exactly [Py+F,Py+S+P-F]; every used divisor is proper in a number also containing Q. Consecutive y intervals overlap except possibly when their gap is 211. At such a gap the missing integer residues are contained in {F-eta,...,F-1} mod P. The first interval begins at F and the last ends at S(P+1)-F because max B=S-1. Thus every value in that range outside the displayed residues is represented.

For MPQ, the identity E=S(P+1)-210(t+1)Q gives E<=S(P+1)-F since Q>P>=L>=6(F+210); E<F is handled by the inherited low-excess certificate. If E>=Q+F, the unused proper divisor Q can additionally be selected, so E and E-Q must both fall in the bad residue set for a weird example. Hence Q mod P lies in the cyclic difference set. This condition is necessary, not sufficient.

The same screen is valid for MP^a Q^b whenever its actual E lies in [F,S(P+1)-F], since the construction uses only rows 0 and P. For any 1<=j<=b with E>=F+Q^j, the unused single divisor Q^j gives the additional necessary condition Q^j mod P in the same difference set. This conditional extension does not establish that a non-singleton excess is inside the window and supplies no general P²- or Q-power exclusion.

## Localization to five actual gaps

Assume additionally that the proper-W sums have gap <=2, their W translate and the complete low bridge have no gap >2 except between s(W)=W-210 and W, and the bridge overlaps the proper-M center. Reflection about s(M)=M-210 shows that the only possible gap-210 right endpoints in proper-M sums are W and M-W. Since Y(M)=A union (M+A), its only possible gap-210 right endpoints are H={W,M-W,M,M+W,2M-W}; the middle endpoint M arises between s(M) and M. These are possible endpoints, not assertions that every gap actually survives the bridge.

A 211-gap b<y in the reserved-1 set B creates a 210-gap b+1<y in Y(M), with the same right endpoint. Therefore every unrepresented integer in the entire singleton-screen range is in one of the actual intervals Py+[F-eta,F-1], y in H, rather than merely in the corresponding residue class.

For MPQ, if E>=F+3Q, the Q-row divisors Q and 3Q are unused by the window construction and are proper because 3|M. Thus E, E-Q and E-3Q must each lie in one of those windows in a weird candidate. Hence Q/P and 3Q/P must each be within (eta-1)/P<1 of positive differences of H. The inherited Q/P<M/210 and M>=4W imply the only positive H-differences small enough are W or 2W; these cannot approximate both x and 3x to within 1 when W is large. Therefore E<F+3Q. This bound, Q/P<M/210 and M>=4W place E below the second window, so E is in the first. If E>=F+Q, then E-Q is in the screen range but lies below that first window because Q>eta, a contradiction. Consequently
PW+F-eta <= E <= PW+F-1,   E<F+Q,   Q>PW-eta.
Substituting E=S(P+1)-210(t+1)Q confines Q to a real interval of width at most (eta-1)/(210(t+1)). These statements still concern singleton MPQ only and retain all inherited fringe, unitary-core and size hypotheses.

## Exact singleton candidate and congruence sieve

Under the strong fringe, every positive odd multiple of 105 below F is a proper-M subset sum. In the old W rows, the only interval between s(W)=W-210 and W contains no odd multiple of 105; the nearest odd multiples W-420, W-210, W and W+210 are represented by the old center, its endpoint, the W coin, and its translate. The inherited low bridge continues through F.

Let d=210(t+1), Z=E-PW. In the first window Z lies in [F-eta,F-1] and is an odd multiple of 105 because v2(E)=1 and PW is odd. If Z>=0, PW plus an unscaled representation of Z gives E. If Z<=-d, use the P-scaled proper-W sum P s(W), and represent the unscaled remainder as S-(-Z-d), complementing a proper-M representation of the positive odd multiple -Z-d<=F-1. Thus a weird candidate requires PW-d<E<PW.

If Y(M) has no sum in (s(W),W), this open interval is an actual gap even allowing all full M-divisor sums in both rows. Indeed if the P-row sum y<=s(W)-1, the unscaled remainder exceeds 211P-d>S=210P-d; if y=s(W) it exceeds S; and if y>=W it overshoots E. Conversely, if Y(M) meets (s(W),W), the presumed first 210 gap is absent, so the earlier localization gives no weird first-window candidate.

The prior localization also gives E<F+Q, and F<P<Q. Hence E<2Q. Since M is odd, any Q-row divisor other than Q itself is at least 3Q and cannot appear; higher Q powers are also unavailable in the singleton. Therefore, after the exact branch, freshness and primality hypotheses, a singleton candidate is weird exactly when Y(M) has the old gap, E is in (PW-d,PW), and either E<Q or E-Q is not in the proper-M subset-sum set. Its only possible Q is floor((S(P+1)-PW)/d)+1; the strict-gap test must still be applied, especially when the quotient is integral.

For the optional sieve write n=t+1 and W=105K. If n divides (L-1)(2L-K), then S(P+1)-PW is congruent to 0 or 105n modulo d=210n. Strict-gap membership rules out residue 0 and forces E=PW-105n. Since L and K are 1 mod 128, P=L+n-1 is n mod 4 and W is 105 mod 4; hence E is divisible by 4, contradicting v2(E)=1. In particular n dividing 8064 is excluded. This is an exact singleton criterion conditional on the inherited recovered core and fringe, not a general odd-weird classification.

## Arithmetic test for the old W gap

Suppose M=WU is unitary, all prime bases of U are at least 393401>g+1, and W's proper subset sums contain [g,s(W)-g]. Then Y(M) misses (s(W),W) exactly when every prime base of U exceeds W. For the forward direction, a prime u of U lying in the gap itself fills it. If u<=s(W), the integer interval [s(W)+1-u,W-1-u] meets [g,s(W)-g]: u>=g+1 gives its lower endpoint <=s(W)-g, and u<=s(W)=W-210 gives its upper endpoint >=209>=g. Thus u plus an old proper-W subset sum fills the gap. Conversely, if every prime of U exceeds W, a subset sum below W can only use W divisors and omit W itself, so it is at most s(W). Freshness rules out a base equal to W; W is composite in this seed lane. The empty U case is covered by the same reasoning. This removes the giant subset-sum gap test but leaves the separate E-Q membership test in the singleton criterion.

## Minimal abundant box with P exponent one

Under the same lopsided recovered hypotheses, put X=MP, d=D(X)=210(t+1), and T_Q=2X-dQ. If a Q-power is abundant then T_Q>0. If XQ is deficient, its excess T_Q-d is negative; since T_Q and d are multiples of 210, 210<=T_Q<=d-210. If T_Q=d, XQ is perfect and its higher extensions are semiperfect. For the deficient-singleton case,
E(XQ²)=T_Q(Q+1)-d,    sigma(X)-E(XQ²)=(d-T_Q)Q>=210Q.
The lopsided inequalities and F<=L/6 imply d+F<Q. Consequently F+3Q<E(XQ²)<sigma(X)-F. The five-window argument therefore applies to E, E-Q and E-3Q, using the distinct proper divisors Q and 3Q, and rules out all three being missing. Hence XQ² is semiperfect, as are all its higher extensions.

If XQ is already abundant, it may be a semiperfect divisor or one of the exact singleton weird candidates described above. This argument reduces any hypothetical weird ray to that earlier singleton candidate; it does not prove the singleton absent.
