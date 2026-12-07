# Donor selection at the actual excess 2 or 6

Nonexistence I, 7 December 2026. This specializes `selected-denominator-budget-terra.md` and does not claim to exclude either excess.

For odd N, H=gcd(N,σN)=gcd(N,E). If E=2 then H=1, so every retained cofactor M has gcd(M,σM)=1: the common-gcd allocation method cannot supply any extra denominator cancellation. Also σN=2N+2≡0 mod 4, so N has at least one odd-height prime block. In the three-pair selection theorem, the square-cofactor averaging factor is therefore at most 2^(6/n), rather than the unconditional factor 8, for n=ω(N)≥6.

If E=6, H is 1 or 3. If 3∤N the same donor obstruction applies. If 3|N, a different input prime block must supply 3 in σN because 3∤σ(3^a). When n≥6, place the recipient 3-block and one supplier block in a single deleted pair, and choose four more blocks for the other two pairs. Each of the latter two retained cofactors contains both recipient and supplier, so each of their cofactor gcds is divisible by 3. Consequently for this same actual N and E,

    ∏gcd(M_i,σM_i) ≥9,  and  ∏[M_i/gcd(M_i,σM_i)] ≤ N³/(9∏T_i).

If all three M_i are nonsquares this is the corresponding bound for the true physical crossing denominators B_i. When N is weird, 5∤N because E=6=1+5 would otherwise be a sum of distinct proper divisors. These statements supply a conditional denominator budget, not an exclusion or a claim that such an N exists. If a=v_3(N)≥2 then v_3(σN)=1, because σN=2N+6; if a=1 no such exact output-valuation claim is made.
