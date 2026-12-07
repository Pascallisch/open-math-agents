# Mixed square/quartic supplies: rootedness, a formal long component, and a physical break

Nonexistence I, 7 December 2026. This continues the full-exception T29 unit and denominator result in `t29-unit-denominator-audit-terra.md`. The project's dyadic comparable-base supply graph and its row-capacity argument are in `actual-excess-directive/angular/order/mixed-height-denominator.md`; Pollack's denominator peeling is recorded in `literature/ultra-20261206/normalized-core.md`. The formal gadget below is not an integer solution or a realization of the cyclotomic edge equations. It shows the particular valuation/residue bookkeeping does not by itself control component length when bases may have unrestricted spread.

## Every input is forward-reachable from the denominator

Let m be an odd square with fixed reduced 1<I(m)=A/B<3. Draw an edge from an input p to an input q if q divides σ(p^{a_p}). Let the roots be the input primes dividing B. Every vertex is directed-reachable from a root. Otherwise let W be all unvisited vertices and R their full block product. No visited source supplies a target in W, and no base in W divides B, so each p^{a_p} in W is fully supplied inside W. Thus R|σ(R). But R is a nontrivial odd square, so σ(R) is odd and its integral I(R)>1 is at least 3, whereas I(R)≤I(m)<3, contradiction. The same reasoning gives at most ω(B) weak components. This is a directed form of the denominator-forcing idea related to Pollack's peeling; it does not by itself bound the length of a component.

## A reachable unbounded residue/incidence model

Set formal α=71/41, with no input 3 or 5. Its 3- and 5-valuation exception budgets are zero. In each copy create 12 square vertices S1,…,S12 of residue 11 mod15 and four quartic vertices A,B,C,D of residues 7,4,13,13 mod15 respectively. Use these source→target edges:

* S1–S4 each send to A and B; S5–S8 each send to C; S9–S12 each send to D. Thus each quartic has four incoming occurrences. The square-row products have residue 7·4≡13 or 13, matching Φ₃(11)≡13 mod15.
* To give every square two incoming occurrences, use donor pairs AC four times, AD once, BD four times, BC once, and CD twice, on S1–S12 in that order. Quartic outdegrees are respectively 5,5,7,7. All are odd, and 11^odd≡11 mod15 matches Φ₅(4), Φ₅(7), Φ₅(13)≡11 mod15.

For n copies, replace each S1_i→B_i by S1_i→B_(i+1 mod n); all degrees and residues persist and the copies become one directed-reachable component. Mark S5 in the first copy as the denominator input 41. Delete the incoming edge A1→S5 and replace its output by the external numerator prime 71; both are 11 mod15. The marked square has one input deficit, every other input has its full 2 or 4 occurrences, and there is one external 71 output. Formally the global output/input valuation ratio is exactly 71/41. The zero 3/5 exception budgets and all displayed mod-15 row-product conditions hold. The root reaches the whole graph. This construction works for every n; `check-t29-mixed-formal-graph-terra.py` checks n=1,2,3 as targeted controls and the explicit pattern proves the general count.

For a grounded first edge, σ(41²)=1723, a prime ≡13 mod15, so the single S5→C edge can be labeled 41→1723. Nevertheless **no claim is made that the remaining outputs are the prime factors of the actual Φ₃ and Φ₅ values, that the edge orders are simultaneously realizable, or that the assigned primes obey size identities**. In particular the quartic outdegrees 5 or 7 exceed the degree-four bound available in the comparable-base theorem: they require substantial downward spread if realized by actual primes. The output product in each row is only checked modulo 15, not as an integer equality. This is exactly the gap that prevents treating this formal family as a counterexample to actual finiteness.

## An actual obstruction at the first longer component

The one literal root in fact exposes the missing arithmetic in this example. Suppose for contradiction that odd m has I(m)=71/41, every height is 2 or 4, and 3,5∤m. The equation 41σ(m)=71m gives 3,5∤σ(m). Since 41|m and 41≡1 mod5, its height cannot be 4, so 41²||m. The exact output σ(41²)=1723 forces 1723|m. Since 1723≡1 mod3, its height cannot be 2, so 1723⁴||m. But

    σ(1723⁴)=8818469965961=6101·1445413861,
    1445413861 is prime and 1 mod15.

That prime is neither 41 nor 71, so it must divide m. At height 2 it supplies 3; at height 4 it supplies 5. Both are forbidden. Therefore no such m exists, at any rank. The primalities and factorization are checked exactly by trial division in the companion script. If m contains 3 or 5, the valuation budgets change and this particular exclusion is not asserted.

Thus this concrete trace yields an infinite-rank physical exclusion for one fixed ratio and zero-budget lane, while the formal family demonstrates why residue/degree propagation alone cannot prove a uniform bound on all longer alternating components. The general fixed-ratio mixed-height finiteness problem remains open.
