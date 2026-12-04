# Two large prime divisors at excess two

If an odd N has σ(N)=2N+2, at least two distinct prime divisors of N exceed 47. The cutoff applies at any size and any exponent. Such a solution would be weird, since its proper divisors cannot have a subset summing to 2. The literature scout’s separate argument for [arbitrary excess](smooth-one-exterior.md) needs two primes above 31. This document gives a direct witness search for excess two.

Suppose N=Hqᵇ with H supported through 47, q>47 prime and b≥1. Then gcd(H,σ(H))=1 since gcd(N,σ(N))=gcd(N,2)=1 and σ(H)|σ(N). Every proper divisor is deficient: an abundant proper divisor would force excess greater than 2 at every multiple of odd index at least 3, and a perfect divisor makes its multiples semiperfect. Write d=2H−σ(H)>0. Because E(Hq)=σ(H)−dq and every positive excess grows under a prime extension, while saturation at q must permit abundance, one obtains

    (σ(H)−2)/d ≤ q < 2H/d.

For fixed H the width is only 1+2/d. For a box of possible H whose lower corner is h and whose upper index supremum is U, one can replace the left endpoint by (σ(h)−2)/(2h−σ(h)) and the right endpoint by 2/(2−U) whenever U<2. The lower bound follows by increasing I(h) and decreasing 2/h, or directly from (q+1)I(h)−2q≤2/h at a solution. It applies when I(h)<2.

The first program enumerates every possible radical of H. At p in a chosen radical, skip precisely those exponents e for which another chosen prime l divides σ(pᵉ). This forbids l|e+1 when p≡1 mod l, and ord_l(p)|e+1 otherwise. All admissible exponents are retained. The code starts with q unbounded; when the integer interval is narrow, it checks each possible prime and every power. At the last unresolved p with complementary fixed factor h, the exact linear equation is

    pᵉ [2h−p(2h−σ(h))] = σ(h)+2(p−1).

In an exponent box an upper index at most two cannot contain a solution; a nondeficient lower corner needs checking only once since its higher multiples cannot be odd weird of excess 2. Every recursion in the actual replay terminates. The result was 401366 smooth-body nodes, 567077 fixed-exterior nodes, and zero solutions. The separate three-way tree confirms the case with zero exterior primes.

The second program grows all bases together and forbids any prime dividing an already fixed geometric sum. First compute the sharp upper bound on I(H) for deficient 47-smooth inputs with gcd(H,σ(H))=1. A separate replay loops over radicals and skips inadmissible exponents. Both give 310880299538659200/155440150231700659. Open coordinates can attain their limiting factor simultaneously while preserving coprimality: take their exponents divisible by all l(l−1) over the chosen base primes l. The common lower corner and fixed geometric sums must themselves allow the chosen radical. Saturation then gives q≤336180535. A second binary exponent tree traverses all possible q and b up to this bound on the **prime only**, with 615992 interval boxes and 1126373 fixed-external boxes. It found zero solutions. Both search programs recovered 1575=3²5²·7 on a shifted excess-74 control. The shift is solely a positive test of the solver.

To replay these results:

    python -BI coprime_margin.py 31 47
    python -BI coprime_support.py 31 47
    python -BI one_external_interval.py 47
    python -BI one_external_two.py 47 336180535
    python -BI smooth_cover_audit.py 47 --check-excess-two
    python -BI one_external_interval.py 5 --control
    python -BI one_external_two.py 5 200 --control

[Unbounded-prime search](one-external-interval-47.json) · [Bounded-prime replay](one-external-two-47.json) · [Sharp upper bounds](coprime-support-check.txt).
