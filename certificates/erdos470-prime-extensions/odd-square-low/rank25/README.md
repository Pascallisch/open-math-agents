# All 25-prime cofactors at excess 135 are excluded

Suppose N=3ᵃ7ᵇt is weird, a≥4, b≥2, gcd(t,21)=1 and σ(N)−2N=135. **Then t has at least 26 distinct prime factors, so N has at least 28.** No upper bound is imposed on N, the primes, or their multiplicities. The result concerns this excess and seed. [Prime-count and exponent restrictions](../README.md)

## The finite list of supports

Since the excess is odd, every exponent in N is even. Each cofactor prime must be 109 or exceed 135 by the exact low-gap test. Its finite index is strictly below p/(p−1), and the seed index is strictly below 7/4. Even the first 24 permissible primes give an insufficient product at their limiting indices. Let R be 7/4 times the product of those 24 limiting indices. Write R=u/v. For a largest prime q at cofactor rank 25, one needs Rq/(q−1)>2, so q≤⌊(2v−1)/(2v−u)⌋=571. In addition, the nine primes

    109, 137, 139, 149, 151, 157, 163, 167, 173

are mandatory. If one is omitted, even taking the smallest 25 remaining primes cannot yield an index above two.

The primary enumeration grows an increasing prefix. For any next choice it completes the remaining positions with the smallest eligible primes to test the largest possible index. Its independent counterpart fixes the mandatory primes and enumerates the other sixteen starting with their largest member. Both recover the same 10,880 prime sets, with the same SHA-256 digest after sorting. All comparisons are rational or integer comparisons. [Transcripts and support digest](results.txt)

## Certifying arbitrary exponents

For each support, a box gives either a fixed exponent or an even exponent at least a specified minimum for each prime. The minimum index is attained at its lower corner N₀. The upper bound replaces each free factor's index by p/(p−1). If the upper bound is at most two, the box is finished. If the lower excess exceeds 135, all larger exponents also exceed it. Indeed raising the exponent of p by one replaces an excess E by pE+σ(N₀/pᵉ), where e was the old exponent. At a nonnegative lower excess below 135, the primary program explicitly checks that increasing each free exponent by two gives an excess above 135. At equality it saves the candidate for independent verification.

The simple verifier starts both seed exponents at 4 and 2. It starts each cofactor exponent at 2, except that p≡2,4 modulo 7 must start at least at 4. It covers the rest by dividing an even exponent into the single current value and every higher even value. It always selects the free coordinate with smallest pᵉ⁺¹. Fixing a coordinate reduces the number of free coordinates. Along a path of only increases, every free coordinate eventually increases without bound. If the limiting index exceeds two, some finite corner along that path already has excess above 135. These facts ensure termination. The simpler calculation visited 100,560,352 boxes.

Two faster checks also use the exact 3-adic budget. Every factor of σ(N) is coprime to 7 and all cofactor primes because σ(N)=2N+135 and those primes do not divide 135. It is also coprime to 5 since N is coprime to 5 and 5 divides 135. The total valuation of σ(N) at 3 is exactly three. Each fixed exponent therefore limits the valuation still available to the remaining coordinates. The programs may skip exponents violating these necessary conditions.

If too many free blocks have a least admissible divisor sum divisible by 3, some must move up to an exponent giving a 3-adic unit. The ratio of the new prime index to the old one is computed exactly. For a remaining budget w, at most w of those blocks may avoid the increase. The faster primary verifier charges the smallest necessary ratios. The independent verifier bounds every compulsory increase by the smallest such ratio. Arbitrarily large admissible even exponents always exist for an individual block. For instance one may take its exponent divisible by every r(r−1) for r in the finite set of forbidden primes together with 3. Its divisor sum is then one modulo each such prime.

The independent exponent search raises a finite corner until its excess exceeds the target. Any solution has a first raised coordinate below that corner. It partitions by this coordinate and its fixed admissible exponent, carrying forward the lower bounds for all earlier coordinates. These boxes are disjoint, and each recursive call fixes another coordinate. It starts every cofactor prime at exponent two and computes its admissible values directly. It checked 706,854 regions. The other valuation-based calculation checked 610,860. All three traversals found zero candidates.

For the next rank of 26 cofactor primes, the 25th prime p already obeys p≤1141. Indeed its successor is at least p+2, giving the necessary inequality R p(p+2)>2(p²−1) with the same R as above. The left-to-right ratio decreases with p, and the comparison changes between 1141 and 1142. The last prime at this new rank remains to be treated.

From this directory, run with Python 3.9 or later and assertions enabled.

    python -BI corners.py
    python -BI modular.py
    python -BI independent.py

The simple and independent programs recover 99,225=3⁴5²7² at its actual excess of 15,357 as a positive control. Codex derived the bounds and performed the computations for Pascal Wallisch, building on the team's prime-power box searches and the seed-gap theorem.
