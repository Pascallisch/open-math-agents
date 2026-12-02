# The minimum prime counts for weird numbers exceed the abundance thresholds

Let n be odd, coprime to 30, and coprime to σ(n). If n is squarefree and weird, then **at least 62 distinct primes** divide n. If every prime exponent is odd and n is weird, then **at least 39 distinct primes** divide n. Both conclusions hold at every size. The previously established exact thresholds for abundance in these classes are 61 and 38. [Abundance thresholds](../README.md)

## Bounding the largest prime and fixing part of the support

For an odd exponent a, p+1 divides σ(pᵃ). Thus n cannot have distinct prime factors p < q with p dividing q+1. For each support, the squarefree abundancy multiplier is (p+1)/p and the strict upper bound with any exponent is p/(p−1). Both decrease as p grows.

The first verifier maximizes the product of multipliers for 60 squarefree primes, or the limiting product for 37 odd-exponent primes. At every node the next smallest compatible primes, with mutual incompatibilities provisionally ignored, bound the best possible completion. Once that completion is itself compatible the optimum at the node is known. Numerical-order inclusion and exclusion resolve the other nodes. The second verifier tests a specified threshold directly and splits on the endpoints of an incompatible pair. The unlimited-prime calculation raises an error if its finite prime table ends before it can certify each upper bound.

If the preceding product is A/B < 2, a squarefree last prime q must satisfy q < A/(2B−A). For arbitrary exponents it must satisfy q < 2B/(2B−A). Thus the largest possible prime at the abundance threshold is **2179 for 61 squarefree primes** or **1109 for 38 odd-exponent primes**. Both bounds are attained by abundant numbers coprime to their divisor sums. The positive examples use a squarefree support in the first case and exponent 81 on the entire support in the second.

With primes now bounded, remove one proposed mandatory prime at a time and repeat the abundancy test. It forces all 42 primes in the source list in the squarefree case and the first 26 in the odd-exponent case. The first eight in both cases are 7,11,17,19,23,29,31,47.

## Representing all excesses at least 46

Let b be the product of these eight primes and P its increasing list of proper divisors. The verifiers obtain b = 24,170,110,349, sum(P) = T = 14,050,484,851 and ordering gap 6. Every integer in [46,T−46] is a subset sum of P. One replay uses a bitset for the initial entries and an interval-extension bound afterwards. The other takes exact unions of integer intervals for all 255 proper divisors.

To cover n, use each distinct prime outside b once as a scaling factor, and then use (a−1)/2 additional factors p² for every pᵃ in n. Let c₀ = 1 and let cᵢ be the cumulative product through step i. The largest product is n/b. Use each list cᵢP. Distinct copies have no overlapping divisors. If two scales differ by a prime outside b, divisors of b cannot compensate for it. If their ratio uses only primes of b, it contains the square of one of them, while b is squarefree. All listed divisors are proper.

Appending an entry d to a list with total V and covered interval [46,V−46] preserves the margin if d ≤ V−91. For a new scaled copy cᵢP it suffices to have 6cᵢ ≤ V−91, by the ordering gap of P. This holds at every step because V ≥ cᵢ₋₁T, each scaling factor is at most max(2179,1109²), and T−91 exceeds six times this maximum.

At the end V ≥ nT/b. Removing the full block at the largest prime q leaves a deficient number, because the remaining primes fall below their abundance threshold. Hence E/n < 2/(q−1), where E = σ(n)−2n. The exact scalar test (T−46)(q₀−1) ≥ 2b uses q₀ equal to the 38th prime at least 7, a lower bound for q in both cases. It follows that E ≤ V−46. Every E ≥ 46 is therefore represented by proper divisors, and its complement represents n.

## Excluding the only remaining excess

Here E ≡ 2 modulo 4. For the product m of the mandatory primes, gcd(E/2,mσ(m)) = 1 because any common odd prime would divide both n and σ(n). Testing the integers below 46 against this condition and the subset sums of 1 and the mandatory primes leaves only **E = 2**.

For 61 squarefree primes write n = mR with the product R of the 19 remaining primes at most 2179¹⁹. The equality 2mR+2 = σ(m)σ(R) requires mR ≡ −1 modulo 2¹⁸σ(m). The smallest positive representative for R is greater than 5.64 × 10⁹³, whereas 2179¹⁹ is less than 2.68 × 10⁶³. No R is possible.

For 38 odd-exponent primes, write n = rv² with r = rad(n). The equality σ(n) = 2(n+1) and the divisibility σ(r) | σ(n) give n ≡ −1 modulo σ(r)/2. In particular r ≡ 7 modulo 8. For every odd prime ℓ dividing σ(r), the residue −r must be a nonzero square modulo ℓ, since −r ≡ (rv)² modulo ℓ. Exactly 7,398 compatible 38-prime supports have limiting abundancy greater than 2. Of these, 1,844 pass the check modulo 8. Only 15 pass the seven odd-prime checks already forced by m. Each of those 15 fails at an odd prime dividing the successor of one of its remaining prime factors. This excludes E = 2 for every choice of odd exponents.

## Reproduce

Use Python 3.9 or newer with assertions enabled. The first support census filters incompatible future primes when selecting a factor and uses modular exponentiation for quadratic characters. The independent census uses inclusion and exclusion, delays the pairwise compatibility test until the completed support, and looks up the actual set of square residues.

    python3 -IB check.py
    python3 -IB audit.py

Codex prepared these calculations for Pascal Wallisch, using the team's compatible-support and divisor-interval methods.
