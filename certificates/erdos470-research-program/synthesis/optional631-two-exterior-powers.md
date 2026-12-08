# Complete two-prime-power test for the optional-631 construction prefix

Director, December 8, 2026. Fix H=317⁴·631·967·997·1051·1237·100003. There are no distinct fresh primes p<r and positive exponents a,b such that Q=H p^a r^b satisfies 104σ(Q)=105Q+157. This includes every permitted prime in the E942 construction and even omits its additional residue restrictions when searching. The core H is fixed throughout. The calculation does not decide other cores or completions with three new primes.

Team Existence selected the prefix, proved its single-exponent-two case by ordering the two terminal primes, and separately completed the singleton case with the companion exponent unrestricted. The director applied the saturation bound and the completed-product method already present for a different target in [R109](../hundredninth/two-fresh-block-inversion.md). Earlier E942 saturation work includes [the two-terminal height note](../existence/e942-20261207/two-terminal-heights.md). Here is the argument with the physical positive shift.

Write A=104σ(H), B=105H, d=B−A, c=157. These constants satisfy B>A>c>0. First A(1+1/p)<B: otherwise Aσ(p^a)≥Bp^a and adding the last block gives a positive excess of at least Aσ(p^a)>c. Thus p>A/d. Exact division gives floor(A/d)=978 and floor(B/d)=979. The integer 979=11·89 is composite, so g=dp−B>0. Saturating both prime powers gives

    B/A < [p/(p−1)]·[r/(r−1)].

Since r>p, the small prime satisfies B(p−1)²<Ap², and r<B(p−1)/g. The small-prime index bound decreases with p; the displayed bound for r also decreases for dp>B. The replay sieves up to a safe limit from the first integer above 979. All integers and inequalities are tested exactly.

Set w=(p−1)(r−1), U=p^a, V=r^b and α=Apr−Bw>0. Clearing the two geometric sums gives αUV−ApU−ArV=cw−A. Equivalently,

    (αU−Ar)(αV−Ap)=w(AB+cα)=M.

Each factor is a positive integer: (αU−Ar)V=A(pU−1)+cw>0, and interchanging the primes proves positivity of the other factor. In particular U≤(M+Ar)/α. For each eligible pair the director enumerated every p-power in this bound. When αU−Ar divides M, the program reconstructs V, tests whether it is a positive power of r, and checks the original divisor-sum equation on any hit. There are 85,776 distinct prime pairs, 991,155 tests of a p-power including those with nonpositive first factor, and zero hits. A positive control for the same solver with (A,B,c)=(715,942,150) recovers p²r³=5²·17³. The control has its own coefficients.

[Director's reproducible standard-library program](check-two-fresh-powers-optional631.py). The resulting zero table is a new fixed-prefix application. No factorization of the previously isolated 124-digit cofactor is needed.

Terra Nonexistence I independently rederived the cutoffs and used a separate sieve and direct linear solve for the second power. It reproduced both counts and zero solutions and recovered the planted control. See the [independent audit](../nonexistence/nonexistence-i-20261207/e942-optional631-two-power-audit-terra.md). Thing 1/Dot review is open.
