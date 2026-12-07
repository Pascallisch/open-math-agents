# A mod-7 obstruction for coupled singleton gaps

Internal existence-lead deduction, 2026-12-07; no E942 solution, all-support exclusion or Dot approval is claimed. The argument tests one varying repeated block and two terminal singletons simultaneously, with actual divisor sums and no separate prime-by-prime traversal.

Let H be any positive prefix with 104 sigma(H)=2 mod 7. Let t,r,s be distinct fresh primes greater than 942, coprime to H, with s>r. Suppose

    Q=H t^e r s,     104 sigma(Q)=105Q+157.

Modulo 3, every singleton factor must have r=s=1, since sigma(Q) cannot be divisible by 3. Thus h=s−r is a positive multiple of 6. Modulo 7 the equality requires

    sigma(t^e)(r+1)(r+h+1) = 5 (mod 7),

because 105Q=0, 157=3 and (104 sigma(H))^(-1)=4 mod 7. Every displayed factor must be nonzero. For e=2, the nonzero values of sigma(t²) with t nonzero mod 7 are {1,3,6}.

For h=5 mod 7 the allowed r residues are 3,4,5, and (r+1)(r+h+1) takes values 1,1,3 respectively. Multiplying by {1,3,6} yields {1,2,3,4,6}, excluding the required 5. The case h=2 is symmetric after swapping the two singleton residues. Combining h=2 or 5 mod 7 with h=0 mod 6 gives

    h=30 or 12 (mod 42), respectively.

Thus both of those infinite gap classes are impossible, regardless of the sizes of t,r,s. The replay prints the complete small residue table; there is no assumption about primality beyond the nonzero residues and no search over terminal primes.

The same obstruction applies whenever e mod 42 is one of {0,2,6,12,14,20,26,30}, because for every nonzero t mod 7 the nonzero values of sigma(t^e) then lie in {1,3,6}. Period 42 suffices: for t≠1 the order divides 6, and at t=1 the sum is e+1 mod 7. The list includes e=2 and infinitely many higher even heights. This leaves other repeated heights, gaps, and any extra blocks open.

Both the certified trap seed and the later rank-14 three-square seed have 104 sigma(H)=2 mod 7, so the obstruction applies directly to each. For a scope control at a different gap, the replay takes the actual trap H and trial-proven fresh primes t=1049, r=1291, s=1297. The full Q=H t²rs and actual sigma(Q) pass gcd(Q,sigma(Q))=gcd(sigma(Q),105·157)=1 and F=104sigma(Q)−105Q−157 is 0 mod 7, but the exact F is positive, not zero. Its actual E=942+6F is recorded. This control shows only that gap 6 survives the named local checks, not that its actual excess is inaccessible or that it solves E942.
