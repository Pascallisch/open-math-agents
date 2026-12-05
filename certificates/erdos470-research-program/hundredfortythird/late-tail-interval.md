# Exact late-tail test after any known interval

Let `N=CB` be odd, `C≥3`, `B>1` and `gcd(C,B)=1`. Let Y denote all divisor subset sums of C, and suppose `[F,U]⊂Y` with `0≤F≤U`. For target n assume `n≥2F` and `q₀=P⁻(B)≥n−U`. Then n is absent from the **proper** divisor sums of N exactly when

1. `n∉Y`; and
2. for every prime `q|B` with `q≤n`, `n−q∉Y`.

If a fresh `q≤n−F`, then `F≤n−q≤U` directly gives a representation from the old coins and the bare prime q. If no such q exists, all fresh primes exceed `n−F≥n/2`, so two cannot be used together. Every divisor involving a fresh prime other than a bare fresh prime is also too large: q² and q times any nonunit old divisor are both at least 3q. Hence one need only test the empty fresh choice and each bare fresh prime; all those coins, and all old divisor coins, are proper in N. This proof does not assume a bound on the number of future prime bases, their exponents, or the relative excess. For a missing target, all later q at most n lie in `n−H_F`, where `H_F={h:0≤h<F, h∉Y}`. For the actual positive excess, any representation proves semiperfection by complement.

## Greedy interval stopping produces the hypothesis

Start with a full divisor sum interval `[F,U₀]` for any unitary old core. Process fresh primes in increasing order, capturing each full prime power whose base q satisfies `q≤U−F+1`. Just its bare coin extends `[F,U]` to `[F,U+q]`, and the entire captured prime power can be included in the new core for the exact tests. When this stops on a nonempty tail, its first prime obeys `q₀>U−F+1`. Consequently any target `2F≤n≤2U−F+1` now satisfies `n−U≤q₀`. If the target is already in the constructed interval, it is represented; otherwise apply the exact late-tail test, using full subset sums of the captured prefix. The condition `n≤2U₀−F+1` at the start suffices at any later stopping width. If the process captures every remaining prime and n stays above the interval, this rule does not settle representation. It also does not give an efficient universal test for full subset sums of the captured prefix. Its content is that an arbitrarily large residual tail collapses to one-scalar queries on that prefix, without assuming n is below three times the original first fresh prime.

## Actual control beyond the original first band

Take `M=975=3·5²·13`, with proper divisor sum `s=761`, and central represented interval `[247,514]`. Its width is 268, so the first fresh prime 233 is captured. For `C=975·233=227175` this certifies `[F,U]=[247,747]`. Target `n=944` exceeds `3·233=699` and is absent from all subset sums of C. Both fresh primes below are above the stopping width 501. The first is at most `n−F=697`, and the second exceeds it.

* With q=503 the target is represented, explicitly `944=503+233+75+65+39+15+13+1`. This remains true at every positive exponent of 503.
* With q=937 the only possible fresh coin leaves 7, which is absent from the old divisor sums (the only old coins at most 7 are 1,3,5). Hence the target stays absent at every positive exponent of 937 and through any later fresh prime above 944.

This is an additive control, **not** a witness: gcd(C,σ(C)) is 39, which does not divide 944, so the target cannot be the exact excess of a unitary C completion. It demonstrates that the method distinguishes two actual late tails even past the scope of the original 3p band.

The literature scout independently audited the stopping implication and confirmed the actual control by a separate subset-sum computation.
