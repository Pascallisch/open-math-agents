# Two repeated bases: finite exponent corners

Consider a normalized d=2 lattice-complete deficient precursor, with fresh odd primes m<p<q, k=p-m>=2, and an abundant completion Mp^a q^b. Saturation of both prime-power indices gives H=m(p-1)-kq>0, hence H>=1 and q<m(p-1)/k<p²/2. For every a,b>=1, exact multiplication gives
(E/(2G))(p-1)(q-1)=H p^a q^b-(m-1)(p^(a+1)+q^(b+1)-1).

The corners do not require the stronger mixed-saturation hypothesis. At (a,b)=(3,2), H>=1 and m-1<p reduce positivity to p^4/q²+q<p². This convex function is below p² at both endpoints q=p+2 and q=p²/2 for p>=11, hence throughout. For a=2, write Delta=H p²-(m-1)q. If some p²q^b is abundant then Delta>0 is an integer. The (2,4) corner is abundant because q^4 Delta>(m-1)(p³-1), using q>p and m-1<p. Thus any abundant both-repeated completion contains an abundant divisor at (3,2), or at (2,j) with j=min(b,4), j>=2. In a weird completion that abundant divisor must itself be weird. This is a finite exponent-corner reduction, not an exclusion.

The stronger asserted inference I(Mp^infinity q)<=2 and I(Mp q^infinity)<=2 does not follow merely because all abundant mixed divisors of the actual number are semiperfect: the mixed exponent needed for abundance can exceed the exponent present. A formal index countercontrol is m=9,p=11,q=43: I(Mp^infinity q)=3872/1935>2, I(Mp²q)=8512/4257<2, and I(Mp²q²)=1342768/671187>2, taking I(M)=16/9. This is not a claim that a qualifying lattice-complete M with m=9 exists. Conditional on both mixed saturated inequalities, the narrower lower bound q>=(m-1)p/k and H<=k-1 is correct; equality would imply p|q, contradicting distinctness. The finite corner conclusion above does not need that extra bound.

## Certified-subclass closure of both-repeat branches

Assume additionally all the certified-subclass hypotheses and previously audited mixed-orientation results: the singleton Mpq must be deficient, and an abundant mixed prefix in either orientation is semiperfect. In an actual candidate with a>=3,b>=2, if either mixed saturated limit exceeded 2, its first abundant mixed prefix occurs by p³ or q² under those earlier proofs and is a divisor of the candidate. Thus both mixed limits are <=2 in this scope, yielding q>(m-1)p/k and 1<=H<=k-1. The upper saturation bound is q<m(p-1)/k. These strict width-one inequalities and q>p rule out p=2m-1; p<=2m-3 and H<=m-4.

Let S=2m-2. The previously audited unscaled, p and q full lattice rows give a complete interval C=[q,U], U=(S-1)q+S(p+1). Its initial length exceeds 2p²: using q>=p+2 and p in [m+2,2m-3], the difference from 2p² is bounded below by the concave quadratic (4m-6)p-2p²+6m-9, positive at both endpoints. Append independent rows in this order: p²Y0, pqY0, p³[0,m-2], p²qY0. The first two row gaps 2p² and 2pq are covered; then p³<=S p². For the last row the available contributions from pqY0 and p³[0,m-2] suffice because
2p²q-S pq=2(k+1)pq<3mp²<=(m-2)p³.
All rows are distinct and proper in Mp³q². The final interval starts at q and ends above S p²q.

For e32=E(Mp³q²)/G, the exact excess numerator and convexity of p^4/q²+q on [p+2,p²/2] show e32>q: the endpoint gap from p² is already greater than 1 for p>=11. Also e32<2H p²q*(p/(p-1))*(q/(q-1))<S p²q, because H<=m-4 and (m-4)(1+1/(m+1))²<m-1. Hence Mp³q² is semiperfect, ruling out actual a>=3,b>=2 candidates.

For a=2 put R=kp+k+1 and X=Mp², whose normalized deficiency is 2R. The singleton Xq is deficient by mixed closure; possible abundant q powers give 1<=tau2=mp²-Rq<=R-1. Because p<=2m-3 and q>=p+2, R<mp<(m-1)q<q². Starting from C, append p²Y0 and pqY0 as above, then q²Y0, whose gap 2q² is less than S pq. This covers [q,Sq²] in Mp²q² and also in Mp²q³. If e2=2tau2(q+1)-2R>=q, then e2<2Rq<Sq² and it is covered. If 0<e2<q, the B low hull gives the isolated residue and the certified G=3 plus/minus low repair. If e2=0, Xq² is perfect. If e2<0, tau2(q+1)<R gives e3=2tau2(q²+q+1)-2R<2Rq<Sq²; R<mp<q² gives e3>q, so Mp²q³ is semiperfect. All cases exclude higher q-power extensions.

This is conditional on the certified precursor, low-hole, lattice and mixed-orientation theorems; it is not a rank-free exclusion without those hypotheses.
