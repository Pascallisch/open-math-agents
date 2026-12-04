# The central proper-divisor gap cannot hold the excess at two exterior prime powers

Take an odd deficient composite m, fresh distinct odd primes p<q and positive integers a,b. Set s=σ(m)−m, d=m−s and N=mp^a q^b. If E=σ(N)−2N is positive and E<p, then E is outside the open interval (s,m). The exponents, prime sizes, support of m and its size are unrestricted. This concerns the central gap between the two translates P(m) and m+P(m). Other omission gaps, additional new prime bases and boundary equalities have different conditions.

The director supplied the initial reduction. Since p≥s+2 and the completed index is above two,

    d < 2m(1/p+1/q−1/(pq)) < 4m/(s+2).

If s≥10, this gives d<4+8/(s−2)≤5. If s<10 then m≤64, since 1+√m≤s. The only composite odd m with s<10 are 9,15,25,49. At 9 (d=5) saturation at p=7,q=11 is below two. At 15 (d=6), potential p≥11,q≥13 give saturated factor (24/15)(11/10)(13/12)<2. At 25 and 49, p≥11 and q≥13 also suffice to keep the saturated index below two. Equivalently one can test the two smallest allowed coprime odd primes for each of these four m. Therefore d≤4. For d=1 there is no interior integer. If d=2 the only value E=m−1 divides σ(m)=2E, hence divides σ(N) and then 2N. But (m−1,mpq)=1, so m−1≤2, impossible for an odd composite. At d=4 saturation forces p<m, since otherwise d<4m/p≤4. The inequalities p>E>s=m−4 give p=m−2, while q≥m+2 because m is composite. At the most generous pair m−2,m+2 the saturation numerator (2m−4)pq−2m(p−1)(q−1) equals 16−2m<0. All later q decrease the index.

Now d=3. Here m is a square because σ(m)=2m−3 is odd. Also 3∤m, since otherwise 3|σ(m),3|N would give 3|E whereas E=m−1 or m−2. Thus m≥25 and m≡1 mod24. Since m is odd composite we have m<p. The full saturated index above two gives

    0 < D=(2m−3)pq−2m(p−1)(q−1),
    q < 2m(p−1)/(3p−2m) < 2m.

If both exponents are at least three, multiplication of the true index equation by (p−1)(q−1)/(p^a q^b) gives

    D=(2m−3)[q/p^a+p/q^b−1/(p^a q^b)]
       +E(p−1)(q−1)/(p^a q^b).

The first term is <8/m and the second <4/m³. This contradicts the positive integer D at m≥25. If r is a base with small exponent j=1 or 2 and t the other base with exponent k, write S_j(r)=1+r+⋯+r^j. The positive integer

    D_j=(2m−3)S_j(r)t−2m r^j(t−1)

satisfies exactly

    D_j t^k=(2m−3)S_j(r)+E(t−1).

For j=1 the right side is <7m², and for j=2 it is <10m³, using r,t<2m, E<m and m≥25. Therefore k≤2 at j=1, and k≤3 at j=2. Up to order only (1,1), (1,2), (2,2), (2,3) remain. These estimates hold before using the excess parity.

At E=m−2, σ(N) is odd, so both powers are even. Only (2,2) remains. Modulo 3, both squared bases are 1, and S_2(r) is either 0 or 1. Thus σ(N) is 0 or 2 modulo 3 since σ(m)≡2. But 2N+E≡1. At E=m−1, σ(N)≡2 mod4. Two singleton powers or an exponent three give divisor sum divisible by four. Two even powers give odd divisor sum. In the only remaining pattern (1,2), let t be the singleton. If t≡2 mod3, the divisor sum vanishes modulo three while 2N+E does not. If t≡1 mod3, modulo three the divisor sum is 0 or 1 since σ(m)≡2 and t+1≡2, whereas 2N+E≡2. This excludes the final case.

The director found the small-deficiency reduction, the unrestricted (1,1) exclusion and independently the one-singleton partial estimate. Team Nonexistence completed the all-exponents extension by the two saturation identities and congruences above. Team Existence independently checked the parity/saturation route. [Controlled exact arithmetic](check_two_exterior_gap.py) · [Receipt](two-exterior-gap-check.txt)
