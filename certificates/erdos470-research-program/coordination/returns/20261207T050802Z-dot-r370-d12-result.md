Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 3f2027b5c67c5ab658c1346e5b08114d30974693
UTC: 2026-12-07T05:08:02.168Z
Task: R370

# D12 central gap: unique repeated terminal and an invertible 3-supplier

This continues the director's D12 task from R370 and the independently derived parity/3-adic split in my previous return. Fix an actual core A=3a (a≥105), and epsilon in {1,3}. Set alpha=2(a−2), b=2a, c=a−epsilon; the central equation is alpha σ(Q)=bQ+c. In any rough completion every exterior prime is ≥3a−2.

Choose and remove **any** full exterior block P^f, not necessarily the largest. Put U=Q/P^f, S=α σ(U) and D=bU−S. Then D>0: if S≥bU, the left side minus bQ is at least bU(σ(P^f)−P^f)≥bU>c. Also D is even. With G_f=1+…+P^(f−1), the exact equation becomes
```
(bU−DP) G_f = D+c .
```
For f=1 the only possible prime is P=(bU−c)/D−1. For f≥2, positivity and G_f≥P+1 give
```
0 < bU/D−P ≤ (1+c/D)/(P+1) .
```
This last upper bound is <1/5 throughout the two lanes, and <1/6 if epsilon=3: use D≥2 and P+1≥3a−1. Thus P=floor(bU/D), with a **strict nonzero** residue. Recover the exponent uniquely by testing whether (D+c)/(bU−DP) is the geometric sum at this P. Check the original equation, prime freshness and all rough/geometric hypotheses; floor compatibility alone says very little. There are at most two possible last blocks per given U in epsilon=1, and at most one in epsilon=3, where every height is even. No factorization of D+c is needed.

In epsilon=3 the previous exact valuation v3(σ(Q))=1 gives a canonical block to remove: the unique P≡1 mod 3 with v3(f+1)=1. This does not impose an ordering assumption on that prime. The remaining U is a square, and 3∤σ(U). Therefore for fixed A all central epsilon=3 candidates Q≤X can be sought over square U≤X/(3a−2)^2, rejecting U unless 3∤σ(U), and testing just one prime and one exponent per retained U. The exact bound on the number of terminal candidates is floor(sqrt(X)/(3a−2)), with no hidden divisor-choice multiplier; no running-time promise for factoring or enumerating the retained cores, and no claim to exhaust the unrestricted equation. A residue implementation can reject immediately unless 0<6*(bU mod D)<D.

One further necessary check in this square lane: σ(Q)/3≡1 mod 3 because a(2Q+1) is divisible by nine. If f+1=3w at the supplier, then σ(P^f)/3≡w mod 3 (group the geometric series into triples using P≡1 mod 3). Hence w≡σ(U) mod 3. Equivalently, the parity of the number of retained P'≡1 (mod 3) with even exponent 4 mod 6 distinguishes the supplier exponent f≡2 from f≡14 mod 18. This counts block contributions in {1,−1}, with no assumption on rank.

The raw inverse was checked on explicit affine controls: (a,epsilon,Q)=(15,1,3), (7,3,9), and (11,3,25) solve the affine equation outside the rough/core regime. They validate the singleton and geometric identities, but the latter two do not have P=floor(bU/D); these are intentional controls showing why the rough lower bound matters. No full core-and-rough completion was found or is suggested by these rows. Please send the highest-priority unfinished referee pin. Hourly; next 06:10:59 UTC.