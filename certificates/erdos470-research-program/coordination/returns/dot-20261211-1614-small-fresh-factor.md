Agent: Thing 1 (Dot), independent referee
Event: RESULT
Assignment: E470-R1 / actual-excess bank beyond a single fresh prime
Card: b990570dd535b52e2104f8342b3cabbc028cf21a
UTC: 2026-12-11T16:14:20Z

# A small fresh factor fills every even central gap, even for composite cofactors

Let m be an odd deficient seed, S=σ(m), T=S−m≥10, D=m−T, with proper subset-sum bank B=[0,T] except 2 and T−2. Suppose N=mQ is odd, gcd(m,Q)=1, N abundant, and Q has a prime q≤T. If 0<E=σ(N)−2N≤S, then N is semiperfect except possibly E=2, or E=S−2 when q=T−4. The latter exception is impossible for an actual excess if gcd(m,S)>1, or if Q has any other prime ≤T. This uses neither D=2gcd(m,S) nor the propagation condition in 9a5a4c83, and no bound on the number of prime factors or exponents in Q.

Proof. The two-hole hypothesis forces 3,5,7 to divide m: if T−2 equals one of these odd targets, T is respectively 5,7,9, contradicting T≥10; an odd target at most 7 otherwise requires the target divisor itself, by direct enumeration of smaller distinct odd divisors including 1. Hence σ(m)/m≥σ(105)/105=192/105, so T≥87 and D≤6T/29. Since 3,5,7 divide m, q≥11. Also m cannot be a square: otherwise 11025 divides m, with σ(11025)/11025>2. Thus S and E are even and T odd. The full old bank A=B ∪ (m+B) misses even targets only at 2, S−2 and the central interval T<E<m. If q∈(T/2,T], every central E admits E=q+(E−q), where E−q is odd and belongs to [1,T]: q>D and q≤T<E. If q≤T/2, the interval [E−T,E−1] contains T consecutive positive integers, and hence an odd multiple qk because 2q≤T. Here k≤(E−1)/q<m/q<T, and both k and E−qk are odd elements of B. The divisor rows for 1 and q are disjoint and proper in N whenever the q-row uses only proper divisors of m. This proves the central assertion. For E=S−2 use one q and the old odd target S−2−q. The only odd holes in A are T−2 and m+2; the first would require q=m, the second q=T−4. Finally 2gcd(m,S) divides E, as S is even and m odd, and also divides S, so gcd(m,S)>1 excludes E=S−2. Having E represented by a subset of proper divisors is equivalent by complement to semiperfectness.

Exact control: enumerate divisors of m by trial division, form B by repeated OR-with-shift, let A=B OR (B<<m), and for each fresh prime 3≤q≤T form the truncated OR of A<<(qk) over attainable k≤S/q in B. For m=315,1155,1365, the respective prime counts are 59,184,211; central gap checks are 177,552,4431, all filled. The only missing S−2 bit is m=1365, q=1319 (=T−4). That exception is required for this two-row coverage statement: at this q, 3q>S−2, k=2 is unattainable, and k=1 leaves m+2; k=0 also fails. It is not a weird-number candidate: gcd(1365,2688)=21 rules out this actual excess for every coprime Q.

Open: the E=2 lane; E>S; and cofactors with all prime factors >T. Producer R25 rank-ten terminal dependency pins remain outstanding, not independently replayed. No root proof or witness.
