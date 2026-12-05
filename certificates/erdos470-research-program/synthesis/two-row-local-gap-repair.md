# Two-row repair: a local window and a primitive control

Let N=Hq^b, b≥1 and gcd(H,q)=1, with excess E satisfying 0<E<N. Let P be the finite set of all subset sums of divisors of H, including 0 and σ(H). Suppose [F,L]⊆P. Define

    T = [ceil((E−L)/q), floor((E−F)/q)] ∩ [0,σ(H)] ∩ Z.

If T contains any t∈P, then E=qt+(E−qt) is a sum of distinct proper divisors of N, using the rows of H and qH. The rows are disjoint because q∤H. If b=1, qH=N is the only non-proper entry in these rows; it cannot occur in a positive subset summing to E<N. Thus the criterion makes N semiperfect. A verifiable sufficient test avoiding a full two-row subset-sum computation is: the target interval T contains at least Δ consecutive integers, where Δ is the maximum difference between adjacent elements of P. Indeed any interval of Δ consecutive integers contained in [0,σ(H)] meets P. This remains true for an arbitrary prime exponent and does not rely on the half-threshold hypothesis.

A tempting but false strengthening is to insist on a single exterior divisor qd rather than an exterior-row subset sum qt. Consider the actual strictly primitive odd abundant N=945=3³·5·7. The three immediate prime deletions 315,189,135 are deficient, while σ(945)=1920 and E=30. For q=3 and H=35,

    P={0,1,5,6,7,8,12,13,35,36,40,41,42,43,47,48}.

The excess 30 is absent from P. A single qd cannot repair it: d=1,5,7 leave 27,15,9, all absent; d=35 is too large. However t=8=1+7 is in P and E−3t=6=1+5 is in P, so 30=3+21+1+5. This is semiperfection via the two rows and works in the all-ordered-pairs-below-half-threshold regime: the six thresholds 2p^a/σ(p^a)·den(σ(y)/y)^2 are 1323/20, 135/4, 245/3, 1215, 175/4, 5103/4 for (p,q)=(3,5),(3,7),(5,3),(5,7),(7,3),(7,5), respectively.

The width of one core interval alone does not ensure that all target values are repaired. In the same H=35, q=3 control, [5,8]⊆P has four terms (at least q), yet 14∉P+3P: t≤4 forces t=0 or 1, leaving 14 or 11 outside P. This target 14 is a structural counterexample, not the actual excess of 945. A gap condition on P in the relevant quotient interval, or an explicitly exhibited t, is essential. The criterion gives no proof that a suitable deletion or interval always exists for least odd weird inputs.
