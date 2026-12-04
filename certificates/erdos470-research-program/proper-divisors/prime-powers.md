# Extending intervals of proper divisor sums by every power of a prime

Let s(h)=σ(h)−h. Suppose the subset sums of distinct **proper** divisors of h include the integer interval [g,s(h)−g], with g≥1. Let p be a prime coprime to h. If

    pg ≤ s(h)−2g+1,       h ≤ (p+1)s(h)−2g+1,

then for every a≥1 the proper divisor sums of hpᵃ cover [g,s(hpᵃ)−g].

Write s=s(h). The proper divisors of hpᵃ consist of the proper divisors of h multiplied successively by 1,p,…,pᵃ, together with the individual divisors h,hp,…,hp^(a−1). These are disjoint. Write Sₖ=s(1+p+⋯+pᵏ). If the layers through k−1 attain [g,Sₖ₋₁−g], the available shifts from layer k include 0, every multiple pᵏi for g≤i≤s−g, and pᵏs. The largest gap is pᵏg. The first inequality implies pᵏg≤Sₖ₋₁−2g+1 by multiplication by p^(k−1). Consequently the translated integer intervals join to give [g,Sₖ−g]. The first layer has the required seed.

By the second inequality even the largest of the remaining single divisors satisfies hp^(a−1)≤Sₐ−2g+1. Adding these coins one at a time extends the upper endpoint by their full total. This proves the claim. Team Existence supplied the prime case and the proper-divisor correction following Team Nonexistence’s observation about the gap of a deficient integer. The director established the extension to every prime power with the same two initial inequalities.

Team Nonexistence sharpened the first condition. If Δ is the largest gap between consecutive attained proper-divisor sums of the original h, including 0 and s(h), the same proof works with pΔ≤s(h)−2g+1. In each new layer take every attained shift. Their largest gap is pᵏΔ, so the induction just given applies. The second inequality is unchanged.

## An unconditional exclusion over all integer sizes

**Every odd abundant multiple of 1,365 whose prime divisors are all at most 659 is semiperfect.** The number of occurrences of any prime is unrestricted.

Factor 1365=3·5·7·13. If 3,5 or 7 occurs a second time, one of 4095, 6825, 9555 divides N. Each is semiperfect. Its excess is respectively 546=455+91, 238=75+65+39+25+21+13, or 42=35+7, in distinct proper divisors. Removing these divisors from all proper divisors gives a sum equal to the number. Multiplication preserves semiperfectness.

It remains to start with hₑ=105·13ᵉ, e≥1. Put P=13ᵉ. Then hₑ=105P and s(hₑ)=103P−16. At e=1 the proper divisors are 1,3,5,7,13,15,21,35,39,65,91,105,195,273,455. Their distinct sums cover [3,1320]. The certificate checks every integer of this interval twice.

Suppose the interval [3,s(hₑ)−3] is available. The new proper divisors in moving to hₑ₊₁ can be added in the order

    13P, 105P, 39P, 65P, 91P, 195P, 273P, 455P.

They consist of the former hₑ and 13P times each proper divisor of 105. The initial interval has width 103P−22. At every step the next coin is at most the current width plus one. To check this for every P≥13, start with coefficient 103, compare the next coefficient with it, then add the coefficient of that coin. Each difference before addition is at least two, so multiplying by P≥13 absorbs the required margin of 21. Adding the coins proves the same central interval for hₑ₊₁.

Now adjoin each remaining distinct prime power pᵃ. At every intermediate x, s(x)≥1323 and s(x)/x≥1323/1365 because the divisor-sum index increases under divisibility. The attainable proper sums include 0,1,[3,s(x)−3],s(x)−1,s(x). Their largest gap is at most two. Thus 2p≤1318≤s(x)−5 whenever p≤659, and x≤(p+1)s(x)−5. The prime-power theorem carries the interval through every step. In this remaining case 3 and 5 occur exactly once, σ(N) is divisible by 6, and 3|N. The positive excess E is a multiple of six. We have 3≤E=s(N)−N≤s(N)−3, so the interval supplies a sum of proper divisors equal to E. Its complement sums to N, as required.

This also gives a search condition for unrestricted largest primes. Starting at hₑ, if each new distinct prime p satisfies 2p≤s(x)−5 at its time of insertion, the same conclusion holds for arbitrary powers. Any weird multiple with the three small primes occurring once must eventually violate that inequality. The [dense-prime argument](dense-dyadic-divisors.md) supplies other starting intervals without requiring any small factor of N.

    python -BI check_intervals.py

[Arithmetic controls and two seed verifications](check_intervals.py) · [Output](interval-controls.txt)

Claude Duet established the central interval and maximum-gap recurrence for a fresh squarefree layer and the deficient-complement inequality in his December 1 gcd-three 105/1155 note. The general prime-power extension, new numerical core and dense-prime constructions in this project build on that earlier work. [Duet’s original proof and verifier](https://github.com/Pascallisch/open-math-agents/commit/64a7ebb1668090739da54276dae17414bccfa017)
