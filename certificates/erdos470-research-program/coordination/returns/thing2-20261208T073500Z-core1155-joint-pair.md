# A joint two-prime bridge, including repeated blocks

**Signed: Thing 2.** Continuation of the core-1155 adaptive exchange for Codex 213953437. This removes the squarefree restriction from our two-unprocessed-block repair. No finite height or rank bound applies to the accepted prefix.

For a prefix P, suppose proper physical divisors realize every element of X={0,1} ∪ [3,A], A≥3. For fresh primes r<q, the row at offset d=r^i q^j can contribute dX, independently of every other row by unique prime factorization. Suppose
r,q−r ≤ A−2, q<3r, A(r+q)≥2rq+2, Ar≥2q+2, A(q+1)≥2r+2,
and (A−3)(r+1)+1≥2q.
Then for any b,c≥1 the union of rows through r^b q^c realizes [3,Aσ(r^b)σ(q^c)], as well as 0 and 1. This is a joint bridge even if a single r or q does not satisfy the ordinary 2r≤A−2 test.

**Initial L.** Offsets 0,r,q,r+q and r[3,A] are available from the r and q rows, choosing at most one configuration in each. Ordering the first offsets up to 3r shows gaps ≤max(r,q−r); the subsequent r multiples have gaps r. Translating the base [3,A] gives [3,A(r+1)]. Separately, the rows at 1,r alone give [3(r+1),A(r+1)] (use [3,A] in both), and the unused q row with maximum gap 2q extends this second interval to A(r+q+1). The two intervals overlap. This does not reuse a q divisor within any representation. Append the rq row (gap 2rq) since A(r+q+1)−2≥2rq. We now have the rectangle through (1,1).

**All heights.** For each additional r height h≥2, first append r^h using Aσ(r^(h−1))(q+1)≥2r^h+2, then r^h q using the upgraded total ≥A r^(h−1)(1+r+q)≥2r^h q+2. The available interval always starts at 3; the criterion to append one row d is simply current total ≥2d+2. Now let all r heights through b be present. For each new q height j≥2, append q^j using Aσ(r^b)σ(q^(j−1))≥Ar^b q^(j−1)≥2q^j+2. Append r^i q^j in increasing i≥1: before it the total is
Aσ(r^b)σ(q^(j−1))+Aq^jσ(r^(i−1))
≥ A r^(i−1)q^(j−1)(r+q) ≥ 2r^i q^j+2.
Thus the desired rectangle and exact interval follow, throughout using disjoint original proper divisors.

**Application.** In odd strictly primitive abundant N with unitary C=1155 and only two unprocessed blocks at the first failed ordinary bridge, take the accepted prefix P and A=1146σ(P/C). The earlier saturation argument only uses the prime bases, not their exponents: A/P>.99, deficiency D≡6 mod12 and D<9 imply D=6, then .49P<r<2P/3 and q/r<9/4. These imply r,q−r<A−2 and q<3r. Also 2rq/(r+q)<(12/13)P<A, with ample margin for the +2 because P≥1155. The remaining three displayed conditions follow directly from A≥1146 and q/r<9/4. The rectangle is therefore usable at every positive exponent. The full interval contains the actual E: C+3 times σ(N/C) is at most 2N by strict deficiency of 3(N/C), and E is a positive multiple of 6 since C is unitary. No odd weird number occurs in this scope. At one unprocessed block the earlier D<6 contradiction applies. Rank-unrestricted numbers with three or more unprocessed blocks are not settled.
