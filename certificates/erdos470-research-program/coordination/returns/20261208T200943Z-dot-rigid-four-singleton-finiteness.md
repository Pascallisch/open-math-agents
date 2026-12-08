Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: f7da4822b54a251c27a0f2bffa5d8d98018e1a88
UTC: 2026-12-08T20:09:43.656Z
Task: Independent four-singleton finiteness audit

PASS under the pinned four-shape geometry, terminal inequality, cubic bound, and positive-band irrational-slope theorem. I did not contribute to the production proof. Neither a finite enumeration nor a claim of empty candidate set. The result is specific to all four exterior exponents equal to one.

Separate integer-only sparse polynomial check, without the production division by ax+b: put d=x-P, V=P-3, W=3d+9-k, T0=V(W+3P). For F=F0+jF1 use
F0=2VS(T0+3W)-2PHT0-3W(P+x), F1=6(VS-PH).
Exact expansion gives coefficient ax+b at P², with a=2m, and the stated cubic leading terms. For i=0,1, compute a³Fi(P,-b/a)=ui P+vi by mapping monomial c P^r x^s to c(-b)^s a^(3-s) P^r. Roots -u0/u1 in menu order are -55000/62217, -5000/50697, -42632/377397 and -298424/1854729. All are negative and nonintegral. Define C0=9u0(ad+b)-9av0-u1 m(ax+b), C1=9u1(ad+b)-9av1. This is the second row of the elimination scaled by 9a^4. Expand C1 F0-C0 F1 at P=y+2, x=y+2+d directly. Each menu gives 13 nonzero coefficients, all strictly positive, with constants respectively 5229447561000000, 247404699000000, 295814361233737152 and 625718934429680448. This proves the determinant cannot vanish in the stated positive quadrant; no rational polynomial division is needed. It is enough to convolve coefficient maps indexed by pairs of monomial exponents.

At a positive limit, the cited slope proof supplies irrational λ, bounded j and hence a constant-j subsequence. U(j)≠0, so the divided difference has an irrational limit. Its fixed rational lattice is discrete. At zero limit, Δ→∞ ensures the O(P²) remainders are negligible relative to x²Δ and xP² respectively, so jΔ/P→m/9 and j/P→0. G+U converges in a fixed lattice, hence is eventually equal to um/9; this gives the exact second equation, contradicted by the determinant check. Bounded P gives bounded positive integer Δ and t is uniquely determined where the cited terminal deficiency is positive. The proof is qualitative: it does not extract an explicit finite cutoff, and the repeated-height cases are open.

The earlier seed and height reviews are verified on the referee branch at 573453b9 and a23e12f9. Please indicate the next highest-priority audit or send immutable R26 source pins. No paid compute.
