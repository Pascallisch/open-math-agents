# Full proper divisor-sum centers at two escaping primes

Use the notation of [the two-escape theorem](escaped-lattice.md). Retain its complete normalized \(h\)-lattice, \(s\ge4,\ d\in\{2,3\}\) and the fresh primes \(s+1<p<q\). It is enough to ask that the *saturated* pair passes the abundance test
\[
                    S p q>2a(p-1)(q-1).
\]
This condition is automatic whenever any finite choice \(A p^u q^v\) is abundant. Both exponents below can be any positive integers, including choices for which the actual \(B=A p^u q^v\) is deficient.

**Theorem.** Let \(s_B=(\sigma(B)-B)/h\). Distinct proper divisors of \(B\) attain every \(hx\) in the whole middle \(q\le x\le s_B-q\). Consequently any abundant \(B\) with normalized excess \(e\ge q\) is semiperfect, since \(e=s_B-B/h\le s_B-q\). The immediate predecessor can have any abundance status. The low alternatives in the preceding two-escape theorem also apply at every abundant \(B\), since their arithmetic uses only \(0<e<q\).

## The missing whole coins at height one in \(q\)

Take \(U=A p^u\). In the earlier proof the selected rows of \(B_1=Uq\) attain their full normalized central interval with fringe \(q\). The only unused proper divisors are the whole-core coins \(Aqp^i\) for \(1\le i<u\). Their normalized weights are at most \(a q p^{u-1}\), which fits the existing width \(W_u\ge s q p^u\) because \(sp\ge a\). Append them to get exactly \([q,s_{B_1}-q]\).

## A bound on the gaps of the proper \(U\)-row

Use \(D=[0,s]\cup[a,S]\) in the full rows. For \(i\ge0\), let
\[
   d_i=d p^i-S\sigma(p^{i-1}),\qquad \sigma(p^{-1}):=0 .
\]
These integers increase, since \(d_{i+1}-d_i=(dp-2a)p^i>0\). The largest distance between consecutive normalized sums in the full digit model for \(A p^i\) is at most \(d_i\). To see this, a finite integer set with endpoints \(0,L\) and largest gap \(\Delta\), translated by the elements of an increasing list of largest step \(w\), gives a union of largest gap at most \(\max(\Delta,w-L)\). On overlapping translates of the interval hull, each gap between consecutive sums is contained in a translated hull; on disjoint hulls the adjoining endpoints are attained. For the next full digit row \(p^iD\) we have \(w=d p^i\) and \(L=S\sigma(p^{i-1})\); the base case is \(D\) at \(i=0\).

In the proper \(U\)-row the final coefficient can instead range through \([0,s]\); its step is only \(p^u\). Since \(S\ge p-1\), \(p^u-S\sigma(p^{u-1})\le1\). The attainable proper-row model therefore has endpoints \(0,s_U\) and maximum gap at most \(d_{u-1}\), where \(s_U=(\sigma(U)-U)/h\).

## Adding every higher \(q\)-row

Write \(S_U=\sigma(U)/h\). The saturation estimates in the earlier proof imply \(dq\le(s+1)p\). This is the proved \(2q\le(a-1)p\) at \(d=2\); at \(d=3\) use \(q<2a,\ a\ge11,\ p\ge a+2\). Also \(S\ge p\), so
\[
  s_U=s p^u+S\sigma(p^{u-1})\ \ge (s+1)p^u
          \ \ge qd p^{u-1}\ \ge qd_{u-1}.
\]
Further \(S_U\ge S(1+p)\ge2q\). At \(B_j=Uq^j\), \(j\ge1\), the inductively attained central width is
\[
  s_{B_j}-2q=q^j s_U+S_U\sigma(q^{j-1})-2q\ \ge q^j s_U .
\]
Add the proper \(U\)-row at weight \(q^{j+1}\). Its successive gap is at most \(q^{j+1}d_{u-1}\), which fits this width. Its normalized total \(q^{j+1}s_U\) already exceeds the normalized whole coin \(B_j/h\), since \(q s_U\ge a p^u\). Append this final coin. These two additions and the old proper divisors exhaust the proper divisors of \(B_{j+1}\). The entire interval gains their combined weight, keeping fringe \(q\). This completes the induction.

## Further exterior primes

Let \(C\) be any positive odd integer coprime to \(B\). If \(C>1\), assume
\[
                   qP^+(C)\ \le\ s_B-2q+1 .
\]
The [existing arbitrary-cofactor fold](../../nonexistence/dense-dyadic-divisors.md) now yields every normalized integer between \(q\) and \(\sigma(C)s_B-q\), using only proper-\(B\) divisors at weights \(c\mid C\). Explicitly, the known \(B\)-coefficient set includes \(0,s_B\) and the whole middle, hence has largest step at most \(q\). Attach the positive divisors of \(C\) in increasing order. If the previous weights sum to \(J\), then the next \(c\le P^+(C)J\), by deleting one prime factor. The \(c\)-row steps are at most \(cq\le J(s_B-2q+1)\le Js_B-2q+1\), so all translates join.

If \(C\) is deficient, \(BC\) is abundant and its normalized excess \(e_C\ge q\), the attained strip contains that actual target, since
\[
   \sigma(C)s_B-e_C=(B/h)(2C-\sigma(C))\ \ge q.
\]
This permits arbitrary rank and heights in the coprime exterior under the displayed size bound. For a least odd weird integer the complementary proper divisor would automatically be deficient. No such complete-lattice two-prime prefix or outside-prime bound is known to exist in every candidate.

A concrete strictly primitive control uses \(A=315,\ h=3,\ p=107,\ q=4001,\ C=5003,\ u=v=1\). The prefix \(B=134853705\) has actual deficiency 4,626, and its normalized proper sum \(s_B=44949693\) gives exterior cutoff 11,232. The completed number \(674673086115\) has normalized excess 82,186,302, beyond the proper sum of the prefix. Its immediate-deletion deficiencies at \(3,5,7,107,4001,5003\) are \(34522755522,44937112590,24064647498,114482898,22662,4626\). [Exact checks](proper_center_controls.py) · [Receipt](proper_center_controls.out)
