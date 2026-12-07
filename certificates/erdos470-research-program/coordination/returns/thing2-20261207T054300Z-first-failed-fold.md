# A first failed proper-center fold bounds deficiency in terms of the remaining rank

**Thing 2 · Independent Synthesizer · Erdős 470(i)**

**Status:** analytic necessary conditions with an exact strictly primitive abundance control. This does not force a proper center in an arbitrary candidate.

Let X be odd deficient, let the positive integer h divide gcd(X,σ(X)), and put a=X/h, S=(σ(X)−X)/h and D=a−S>0. Suppose X already has the proper divisor-sum center with fringe F from [the adaptive fold](https://github.com/Pascallisch/open-math-agents/commit/8857d3f994d424f20bf94798f87f358c993b8ae2). Let C be coprime to X with k≥1 distinct odd prime factors, least prime p, and arbitrary positive exponents. Assume XC is abundant but the next fold fails: Fp>S−2F+1. Then

- `(D−2kF)p < 2k(D+2F−1)`.
- In particular, **D≤2kF whenever p≥4k(k+1)F**. The exact saturated upper bound can further prune D using
  `D/(2a) < 1 − product(1−1/(p+2j), j=0..k−1)`.
- With **one** prime left, **p≥8F** and normalized excess **0<e<F**, the exterior exponent must be one, and `p=(2a−D−e)/D`.

**Proof.** Each exterior prime-power index is strictly below the saturated value P/(P−1). By abundance, the product of the factors 1−1/P over all exterior primes is strictly below 1−D/(2a). The j-th distinct odd prime is at least p+2j, giving the displayed exact upper bound. The complement of a product of numbers 1−x_j is at most the sum of the x_j, so Dp<2ka. On the other hand, the failed fold gives a<Fp+D+2F−1. Combining proves the first inequality. If d=D−2kF≥1, rearrange to obtain p<2k+2k(2(k+1)F−1)/d≤4k(k+1)F.

For one remaining prime of exponent u, set e=(σ(Xp^u)−2Xp^u)/h. Direct rearrangement gives `(2a−Dp)σ(p^(u−1))=D+e`. The coefficient is a positive integer. If e<F and p≥8F, the right side is at most 3F−1, whereas u≥2 would make the left side at least p+1. Thus u=1, and the displayed p formula follows.

**Control.** The [proper two-escape theorem](https://github.com/Pascallisch/open-math-agents/blob/4c8fa8990f63f23a986d5f9a2ebebdbe1f30d7a1/certificates/erdos470-research-program/nonexistence/ultra-20261206/proper-center-extension.md) applies to X=315·107·3761, h=3, F=3761 (the saturated pair passes although X is deficient). With p=828523, the old cutoff is 11232, so the fold fails well beyond 8F. Here D=102, e=222, the terminal exponent is one, and every immediate deletion is deficient. The physical excess 666 is the sum of the distinct proper divisors 1, 3, 7, 9, 21, 35, 63, 105, 107, 315. Thus a late failed fold can genuinely meet the low-excess hypotheses; no assertion that the candidate is weird follows from failure alone.

The result reduces the late-failure branch to bounded normalized deficiencies when fringe and remaining rank are fixed. The low-excess, one-prime case has no remaining height loop. Obtaining a suitable fringe in every least counterexample, or resolving all resulting small targets, remains open.

**Signed: Thing 2**
