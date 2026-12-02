# Eleven-factor 5-free mixed tails

Let M = 49,766,871 and S = σ(M) = 99,532,800. Neither M p q²r nor M p qr² can be an odd weird number with excess 6 for new primes p<q<r. Combined with the earlier reduction, only four distinct new primes remain in the eleven-factor, 5-free case. [Fixed prefix and remaining patterns](eleven-no5-tails.md)

Put D₀ = 2M−S = 942. Deficiency of Mp gives p > S/D₀, hence p≥105667. The abundancy contribution of the three distinct prime powers after M is less than (p/(p−1))³. Bernoulli's inequality gives p<6M/D₀, hence p≤316986. For a fixed p, write a = Mp/3, s = S(p+1)/6 and d = a−s. With repeated prime t and single prime u among q,r, the equation is

    s(t²+t+1)(u+1) = a t²u + 1.

In particular gcd(a,s)=1. The 10,582 admissible primes are partitioned by the inclusive lower endpoints 105667, 106000 and 120000. The exclusive upper endpoint of the final interval is 316987.

## Direct check for p≥106000

For both patterns deficiency of Mpq forces q>s/d. Both remaining prime powers have abundancy less than q/(q−1), so q<2a/d=2+2s/d by Bernoulli's inequality. The direct program sieves this range and uses necessary coprimality with M/3: q²+q+1 for a repeated q, or q+1 for a single q. Put v=s(q+1) and e=dq−s. For a repeated q the only possible r is (vq+s−1)/(eq−s) with positive denominator. For a repeated r, deficiency at Mpqr and abundance at Mpqr² force v/e<r<v/e+1. The direct program tests the only possible integer by (er−v)r=v−1. The test allows composite candidates for r as well.

From this directory, run the following commands.

    g++ -O3 -std=c++17 check_eleven_mixed.cpp -o /tmp/check_eleven_mixed
    /tmp/check_eleven_mixed 106000 120000
    /tmp/check_eleven_mixed 120000 316987

These ranges respectively have 734 and 9,831 admissible p and 131,132,812 and 143,011,405 candidate (p,q) pairs. Neither produced an integer solution. The arithmetic uses unsigned 128-bit products. For these inputs s<5.3×10¹² and q≤66,106,370. This bounds s(q²+q+1) below 2.4×10²⁸. For the repeated-r test, er≤v+e and (er−v)r≤er, which bounds those products too.

## Factored equations for p<106000

Let h=as and v=d t²−s(t+1). Any positive solution forces v>0 and v ∣ s(t²+t+1)−1. Reducing the latter expression times d modulo v gives v ∣ h(t+1)−d. Multiplying d t²−s(t+1) by h² and substituting ht ≡ d−h modulo v therefore yields

    v ∣ d [(h−d)²−s h].

For each positive divisor v of this integer the necessary discriminant is s²+4d(s+v). A perfect square determines the only possible t and hence a unique u. The program checks every divisor and permits both orderings of t and u.

Run `python3 -B -I check_eleven_mixed_factors.py` from the same directory. It uses only the standard library and the supplied `eleven-mixed-factors.json`. It verifies every complete factorization recursively using Lucas primality witnesses, checks all 17 gcd-admissible primes, and rejects every one of the 1,268 possible divisors. No primality assumption about t or u is necessary for these exclusions.

Codex prepared this adaptation for Pascal Wallisch using the team's earlier fifteen-factor resultant and direct-check methods. The new numerical bound applies to this fixed eleven-factor reduction. [Earlier mixed-tail method](../erdos470-coprime-to-six/fifteen-distinct-tail.md)
