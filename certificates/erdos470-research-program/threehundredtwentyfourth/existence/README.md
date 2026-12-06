# Prospective smallest-powered E=6 scan

Scope: odd 5-free N=m²p^a q r, m≤10^8, p<q<r distinct fresh odd primes, and odd a≥3. Only this ordering is handled. All arithmetic in the endpoint bounds and equations is GMP integer arithmetic. The program never silently asserts primality from a probable-prime result: a plausible terminal value for which GMP returns only probable prime is marked `OPEN`; a `CERTIFIED_HIT` additionally has exact reconstructed σ(N)−2N=6.

Build and run, choosing explicit resource caps:

    g++ -O2 -std=c++17 smallest-powered.cpp -lgmpxx -lgmp -o smallest-powered
    ./smallest-powered M_MIN M_MAX PRIME_TABLE_MAX MAX_STEPS MAX_INTEGRAL_OUTPUTS

The prime table cap may not exceed 20,000,000 and M_MAX may not exceed 100,000,000. All potentially relevant primes beyond the chosen table, the global step/output limits, any unexpected identity failure, and uncertified probable-prime terminals cause an `OPEN` line and exit code 2. The first 30 table-open examples are printed and the summary counts all of them. Only `status=COMPLETE` with exit code 0 means the requested bounded m interval was exhausted under this program; it is not a claim about other orderings or m beyond the interval. Every positive integral terminal endpoint reached is printed, including nonordered or composite ones. No fixed exponent limit is imposed.

The first-base bound uses the monotone necessary inequality s·p(p+3)(p+5)>2m²(p−1)(p+2)(p+4). For A=dp−2m²<0, odd powers are enumerated only while (−A)p^a<s; each uses the exact final two-singleton inverse and q<2S1/D1. For A>0, q<2sp/A; writing C=s(q+1), F=6(p−1), J=−(sp−Aq), the exact terminal equation is (C+Jp^a)r=pCp^a−C−F. When J<0, positivity bounds p^a<C/(−J). When J>0, r<pC/J and (pC−Jr)p^a=C(r+1)+F give a finite power bound. J=0 is excluded by q|s and q>3, incompatible with gcd(N,σN)|6. These bounds over-approximate permissible primes and powers.

`sanity.py` checks all three algebraic sign cases and an independent bounded direct box of 100,645 q trials. The complete m≤199 control has no open intervals and zero integral endpoints. The 10^7-addressed pilot used prime cap 200,000 and 2,000,000 steps; it stopped at m=180999 with 65 table opens and zero integral endpoints, hence it is explicitly **not** a completed 10^7 scan. The separate native optimized implementation is not this code.
