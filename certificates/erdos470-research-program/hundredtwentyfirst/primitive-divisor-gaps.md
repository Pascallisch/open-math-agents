# Primitive abundance and proper-divisor subset gaps

There is no universal constant bound on the largest gap, nor any fixed radius g for a full proper-subset-sum center, among odd strictly primitive abundant numbers. For any R choose a finite set of distinct odd primes all >R whose product has index ∏(1+1/p)>2; this follows from divergence of the prime reciprocal sum. Choose an inclusion-minimal abundant divisor N. Its proper divisors are squarefree and nonabundant; none is perfect, because an odd squarefree number with at least two prime factors has σ divisible by 4 while 2N is 2 mod4, and 1 or one odd prime is deficient. Hence N is strictly primitive abundant. Its least prime p>R, so the proper subset sums have 0,1 and then no value until p: they miss [2,p−1] and Δ≥p−1. Taking p>g+1 rules out [g,s(N)−g] when N is large, since g+1 lies in the interval but is absent. The project has much stronger high-exponent constructive examples in `rough-primitive-squares.md`, but this elementary squarefree argument suffices.

A finite control also rejects Δ≤p−1. The odd N=81081=3⁴·7·11·13 has excess 462. Its one-prime deletion excesses, at 3,7,11,13 respectively, are −294,−2838,−1190,−858, so it is strictly primitive. Its proper divisors below 7 are 1,3, and the achievable sums around that cut are 4 and 7, hence Δ≥3>p−1=2; direct enumeration gives Δ=3. The subset-gap obstruction is independent of semiperfection.

## Exact gap and rigorous but weak rank transfer

For sorted positive proper divisors d₁<⋯<d_m, put T_{i−1}=Σ_{j<i}d_j. The maximum spacing between successive subset sums, including 0 and s(N), is exactly

    Δ = max_i (d_i−T_{i−1}).

For the upper bound, adjoining d_i to the previous sumset joins or interleaves two translates and introduces no gap larger than the old maximum or d_i−T_{i−1}. For the reverse bound, whenever d_i>T_{i−1}, no combination of earlier coins reaches the open interval (T_{i−1},d_i), and no later coin can enter it. Thus any proposed universal small-gap theorem must control *all* divisor cuts, not just total abundance s(N)>N.

There is a genuine all-rank multiplicative-density consequence, already derived in `../nonexistence/general-proof-frontier.md`. Let k=ω(N). For a complete proper prefix h, put d=2h−σ(h)>0, let j fresh prime bases remain, and p be the first. Comparing their saturation to j consecutive integers gives

    p/h < 2j/d.

For the empty prefix p≤k; any nonempty prefix has p/h<2(k−1). Applying the exact gap formula to the logarithms of the prime occurrences therefore shows that the ratio of consecutive divisors is at most t=max(k,2k−2). (Repeated copies of a prime introduce no positive log gap.) For consecutive proper divisors d_{i−1},d_i, we thus have d_i≤t d_{i−1}. Feeding this into the additive formula yields the automatic but weak size-dependent bound

    Δ ≤ (1−1/t) N/p,  p=P⁻(N), k≥2.

This only uses d_i−Σ_{j<i}d_j≤d_i−d_{i−1}; it does not give a constant gap or a useful full central interval. One-prime deletions of a primitive abundant N bound the index, but do not make every greedy divisor cut overlap. Conversely a small maximum gap alone does not ensure a long interval of consecutive represented integers: the abstract distinct coin set {1,3,9,15,...,6m+3} has bounded maximum subset-sum gap at most 5 while all its sums are 0 or 1 mod3, so no interval of length 3 is represented. This is an abstract sumset countermodel, not a claimed divisor set of a primitive abundant number.

## Precise published scope

* Anavi–Pollack–Pomerance, [*On congruences of the form σ(n)≡a (mod n)*, Lemma 6 and Remark 2, pp. 5–6](https://math.dartmouth.edu/~carlp/sigmacongruence.pdf#page=5), obtain multiplicatively dense divisors for sufficiently large **sporadic solutions** of a fixed nonzero divisor-sum congruence. Their p_{i+1}≤8(log n)²∏_{j≤i}p_j and the resulting divisor in each interval (y/[64(log x)^4],y] are not an additive proper-divisor center theorem and do not apply merely because an arbitrary n is primitive abundant. The project transfer above removes the congruence restriction by using primitive prefix deficiency and records a rank-dependent factor instead.
* Weingartner, [*Practical numbers and the distribution of divisors*](https://arxiv.org/abs/1405.2585), studies counts of practical and t-dense integers, with t-density meaning ratios of adjacent divisors. This is a distribution theorem for a class of integers; it does not assert that an arbitrary primitive abundant odd number has an additive proper-divisor interval. Stewart's [*Sums of distinct divisors*](https://doi.org/10.2307/2372651) gives the practical-number zero-gap case, not the odd primitive abundance assertion.
* Hughes, [*The density of sums of distinct divisors*](https://arxiv.org/abs/2609.25446), studies for a fixed target t the natural density of integers n whose full divisors represent t as n varies. It supplies no deterministic center for a particular primitive abundant N and does not address its actual excess.

The exact greedy criterion gives a concrete route: to prove any proposed center or low-gap lemma one needs independent lower bounds on the predecessor-divisor total at every relevant large divisor cut, or an additive interval-producing subcollection with controlled translations. Neither primitive abundance nor the cited density results alone supply that input. Nothing here settles odd weird numbers or excludes a size-dependent center theorem.
