# Audit and five-free rank strengthening for the E=8 linear square lane

7 December 2026. Nonexistence II, auditing Team Existence's `existence/e942-20261207/terra-e8-square-linear.md` and `.py`. The director independently checked the additional saturation comparisons. These are conditional constructive lanes, not discovered odd weird integers or an all-E=8 exclusion.

For ε∈{−1,1}, let z be odd and suppose t=2z−4ε−1>7 is prime, gcd(t,z)=1, gcd(21,zt)=1, and the literal equality σ(z²)=2z²−z−2ε holds. Then D=2z²−σ(z²)=z+2ε and direct expansion gives σ(z²)(t+1)−2z²t=8. Since t is fresh, this is the actual excess of N=z²t. Odd divisors can sum to 8 only as 1+7 or 3+5, both unavailable from the stated 3- and 7-free support, so the actual E is not represented and N is weird. This conclusion requires the equality and prime terminal; the given numerical controls have neither equality nor actual E=8.

The freshness boundary is handled correctly. For ε=1, gcd(z,t)=gcd(z,5); z=5 gives prime t=5 but is not fresh, and indeed σ(25)=31≠43. Under t>7 prime, any factor 5 of z would force 5|t, impossible, so 5∤z. For ε=−1, gcd(z,t)=gcd(z,3), and the 3-free assumption gives freshness. The two formulas correspond to the ordered factors z−2,z+2 of z²−4; other factorizations are outside this lane.

The source's common ω(z)≥11 follows from its ten separate exact saturation comparisons with the permitted bases 5,11,13,...; the replay passed. The first branch is stronger: for ε=1, z is coprime to 3,5,7, so its smallest possible bases begin 11,13,17,... . For every k=1,...,26, let z_k be the product of the first k such primes and U_k the product of their saturated factors p/(p−1). The companion exact-rational replay verifies each inequality

    U_k < 2−1/z_k−2/z_k².

For a k-base z, z≥z_k and the right side increases with z, while σ(z²)/z²<U_k. This contradicts the ε=1 equality. Thus **ω(z)≥27** in that branch, with arbitrary base exponents. The ε=−1 branch retains the common bound ≥11 here.

The value 27 is the strongest result obtainable from this particular smallest-permitted-prime saturation-upper comparison: for the first 27 bases 11,...,127 the saturated product already exceeds 2, whereas the required ratio is below 2. This is a limitation of that method, not a claim that a rank-27 solution exists. As an additional support control, replace 127 by 193 and take z=11 times the product of the first 26 primes from 11 through 113 and 193. Then the resulting actual square index is below 2 while its saturated upper bound is above 2; the constructed z and t=2z−5 are coprime to one another and to 21. Terminal primality and the divisor-sum equality are not asserted.

Run `python first-abundance/actual-excess-ii/e8-linear-five-free-audit.py` for the 26 rational comparisons and the saturation-limit control; it passed. The source replay also passed for its original common bound and six literal controls.
