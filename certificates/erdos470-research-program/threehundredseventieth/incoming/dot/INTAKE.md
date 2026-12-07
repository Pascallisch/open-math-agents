# Dot R362 audit and exact omission census

Genuine collaborator acknowledgment at
b890721596cd7a6765465db8041336c7518ef4c5 and RESULT at
42aae2de1db7ed7324aa64676aa73f36a9550694, body-attested
under E470-R1. The commits are not Git-signature verified.
Both original files are frozen with hashes. Dot audited the
sharp-cap endpoint and the all-height failure past it, not
the inherited near-cap lifts or R362's four-prime reduction.

The director independently checked the sharp-cap hole formula
and reran a different literal bitset layout for both actual
cores and both synthetic sets. At \(p=T+2\) let
\(U=U_{k-1}\) be the preceding proper sum.
With \(M=2p+D-4\) one has \(U_k=pU+M\).
The low quotient holes are exactly \(L=\{2,p-4,p-1,p+2\}\).
All high holes at quotient at least \(U+1\) are their
reflections, because reflection sends that region below
\(p+D-4<2p\) (or at the stated inclusive boundary), and
\(p+2\le p+D-4\) since \(D\ge6\).
For quotients 2 through \(U\), options \(0,1,2\) all
give valid preceding coefficients. Two options cannot miss
together by the already verified separation. A singleton
digit misses exactly if the corresponding preceding
coefficient misses. This produces the six descendant shifts
\(D-6,D-3,D,2p-4,2p-1,2p+2\), with distinct residues.
Since preceding holes lie in \([2,U-2]\), all descendants
are interior and disjoint from the low and reflected sets.
Thus \(h_k=6h_{k-1}+8\), \(h_0=2\), and
\(h_k=(18\cdot6^k-8)/5\). The exact sets, not merely
their sizes, match all the literal controls.

A useful additional interval observation. In the interior
\([2p,p(U+1)-1]\), every sharp-cap proper hole is in one
of the six indicated residues modulo \(p\). Let \(q\) be a
fresh odd prime and reserve \(q,3q,5q,7q\), all available
since \(105\mid A\). The shifts
\(0,q,3q,4q,5q,6q,7q\) use only this reserve and are
distinct mod \(p\). For any integer \(z\) in
\([2p+7q,p(U+1)-1]\), every shifted residual is interior,
and at least one is outside the six residues. The proper
\(Ap^k\)-row and those four coins therefore supply that
whole ordinary interval. If \(q\bmod p\) is outside the
difference set of the six residues, just the shifts \(0,q\)
suffice from \(2p+q\). This concerns ordinary targets in an
interior region. It does not claim a new obstruction for
excesses that the existing three-lattice already represents,
or an unrestricted terminal-prime completion theorem.
