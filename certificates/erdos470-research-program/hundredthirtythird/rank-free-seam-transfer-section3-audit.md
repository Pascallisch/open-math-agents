# Section 3 audit: matched-deficiency one-window transfer

This reviews `../hundredthirtythird/rank-free-seam-transfer.md`, §3, against the earlier `../hundredtwentieth/seed-transfer-and-comparable-blocks.md`. The hypotheses concern an actually recovered deficient Y with the displayed nonempty ordinary center, spacing and quantitative width. The raw seed 43785 alone is not asserted to supply such a Y.

If F<=sigma(X), the old full-X subset-sum set reaches the start of the Y center, so no additional connector is needed for the global proper-Y gap bound. It also covers every positive multiple of d0=2G through F except possibly X-G: the old proper-X center has radius g<=G, its translate by the full X coin handles the upper old row, and sigma(X) itself is represented. The possible exception is 0 mod4 because K=1 mod4, whereas the actual odd completion excess has v2=1. If F>sigma(X), the separately assumed connector remains necessary for this proof.

The inherited general-seed bounds justify the unchanged split: P under the proper-row cap is handled by the one-terminal theorem; an over-cap predecessor has normalized odd deficiency 1 or 3; k=3 is handled by comparable rows; and k=1 has P=m+t, t>=2 even, Q<mP/t, P<2m, Q/P<m/2 and the seven exponent boxes from the previous transfer. In the lopsided subcase, the prior inequalities m>=6(F+d0), s_X>99d0 and t<2m/s_X give 0<eta=d0(t+1)+2F-1<P, P<=W and P>=d0+2F-1.

After the old seam is split, the full-Y sumset has no d0-gap except possibly at Y. Omitting divisor 1 gives a set of gap <=d0+1, and any gap of size d0+1 must end at that same Y. With the bare P coin reserved and the full Y coin optional, each remaining old coefficient y gives [Py+F,Py+S+P-F], of length (d0+1)P-eta. Thus only J=PY+[F-eta,F-1] can remain uncovered in [F,S(P+1)-F]. Because Q>P>eta, z and z-Q cannot both belong to J. Values [F,F+Q) lie below J since Q<mP/2=PY/d0 and eta<P. The old full row, bare Q and reserved P coins are independent.

For (1,1), the exact E=S(P+1)-dQ lies in the screened range after the inherited low-target certificate. In (1,2) with a deficient singleton and an abundant later Q power, d0<=T<=d-d0 gives E2=T(Q+1)-d>F+Q and S(P+1)-E2=(d-T)Q>=d0 Q; the size margins give d+F<Q. For the other five exponent boxes, the one-window screen provides [F+Q,S(P+1)-F] using only the bare Q coin in that row. Its outside-row width is S(P+1)-2F-2Q+1>=d0 Q, so the residual full Q row joins by the greedy gap lemma without reusing Q. The prior degree table applies via S Q>=d0 P², S P²>=d0(t+1)Q and S P Q>=d0 Q². High actual E joins the top row; intermediate E is already in the lower interval; lower E is in the one-window range or the certified low sums. No second 3Q coin is needed.

No arithmetic or disjointness objection was found, conditional on the cited earlier transfer and the explicit large recovered-prefix hypotheses. In particular, this does not assert an odd weird number, and it does not turn a raw alternate seed into a valid recovered prefix without the missing width and center certificates.

## Actual matched-prefix and lopsided controls

Independent divisor-sum and prime checks verify X=532455, G=231, D(X)=462, and fresh primes 4561,4657 produce Y=11309651426535 with D(Y)=462. A seed bitset has radius 3 and only two holes; successive ordinary cap thresholds are 531988 and 2427484516, so the audited invariant transports this center.

Likewise X=9405, G=45, D(X)=90, and fresh primes 211,14699 produce Y=29169504045 with D(Y)=90. Its seed bitset has radius 8 and four pairwise-separated holes; the respective fold thresholds are 9300 and 1984170. Both recovered prefixes meet the displayed §3 size and F<=sigma(X) conditions. These are actual matched extensions, not merely formal parameter controls.

For the second prefix take primes P=648211693 and Q=852288057370489. Independent SymPy primality, gcd, divisor-sum and integer checks give
N=16115074180713856542359180994762465,
E=6096430955070=PX-17595,
with Q/P>s(X)/2 and PX-44370<E<PX. The following 30 distinct proper N-divisors sum exactly to E: the ten unscaled values 530354619,102349137,15360455,104445,20889,4009,495,45,3,1 and P times each of 5,9,11,15,33,45,55,57,95,165,171,209,285,495,627,855,1045,1881,3135,211. This is a genuine lopsided semiperfect positive control in the former nominal window, not an odd weird witness.
