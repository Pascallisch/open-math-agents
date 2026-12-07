# Small excess when no even block dominates

7 December 2026. This note combines the director's `angular/order/dominant-small-even.md` with strict primitive deletion and the previously published/project excess-four dominant odd-block analysis. It concerns the same actual E. No rank bound or normalized-core coverage is assumed. The semiperfect input below is a countercontrol, not an odd weird number. Independent review remains outstanding.

## A true primitive small-excess obstruction

The odd integer

    N=8925=3·5²·7·17,     σ(N)=17856,     E=6

is strictly primitive abundant: deleting 3,5,7,17 respectively gives deficiencies 1486,114,318,58. Its only even-height block is 5²=25 and 25²=625<N. It also satisfies the director's small-excess scale E≤2N^{1/4}, since 6⁴<16N. Its actual excess is represented by 1+5, so it is semiperfect.

Thus **primitivity, oddness, the small-excess scale, and absence of a dominant even block cannot imply E>6**. The extra weirdness requirement is essential. In fact the only distinct positive odd-divisor representation of 6 is 1+5, so an odd E=6 input is weird exactly when 5∤N. This example deliberately has 5|N.

At E=2 the gap is deeper: every odd exact E=2 input is weird, since 2 cannot be a sum of distinct odd divisors. The earlier exact output-parity lemma already forces every even-height block below √N at E=2. Therefore a general proof of E>2 solely in this no-even-dominant branch would exclude the entire still-open odd excess-two equation. The director's dominant-even theorem does not remove that branch.

## A rank-free E=4 dichotomy

Let N be a **least odd weird** number with E=4 and suppose no even-height block dominates. Since σ(N)=2N+4≡2 mod4, N has exactly one odd-height block q^b, with q≡b≡1 mod4; all other heights are even. Equality of a full block and its unitary complement is impossible, so dominance means q^b>√N.

The unique odd block cannot be a dominant singleton. Were b=1 and q≥H=N/q, least weirdness makes H deficient. From

    4=σ(H)−[2H−σ(H)]q

and σ(H)<2H≤2q, its positive integral deficiency must equal one. H is an odd square, σ(H)=2H−1 and q=2H−5. H>1. If 3|H, the actual excess is 1+3, a proper-divisor representation. If 3∤H, H≡1 mod3, so q≡0 mod3, contradicting its primality and q≥H≥9.

Consequently either every full block is below √N, or the unique dominant block is q^b with b≥5 odd. On the latter branch, the existing `literature/dominant-excess-four.md` theorem gives

    q≡1 mod48,    b≡5 mod48,    b≥53.

That theorem and its underlying multiplier-one analysis retain prior credit. The present observation simply places their branch alongside the no-even-dominant alternative at the same E. Neither alternative is excluded here; in particular the all-sub-√N case remains open.

## Why relative abundance is insufficient

The prior `coprime-sparse-countercontrol.md` constructs odd squarefree strictly primitive abundant semiperfect inputs with arbitrarily large least prime and rank, gcd(N,σ(N))=1 and, by taking its modulus 4, actual E≡2 mod4. These inputs have no even-height block at all. Primitive deletion gives E/N→0 as their least prime grows, so no argument from no-even-dominance plus arbitrarily small **relative** surplus alone can prove weirdness or a fixed positive absolute gap.

Those inputs have uncontrolled, growing absolute E and do not certify E≤2N^{1/4}; in the cited construction the stated lower bound E≫N/P⁺(N) and log N≫P⁺(N) place them outside that small-excess scale eventually. They therefore do not settle the true-E=2 or bounded-E branches. Likewise 8925 tests primitive geometry but fails weirdness. A proof of a new absolute lower bound must use an additional same-E arithmetic or physical-divisor condition beyond these controls.

## A square-cofactor singleton exclusion at E=10

The same odd almost-perfect descent excludes a dominant singleton q for a least odd weird E=10 input whenever H=N/q is square. Dominance and primitive deficiency again give σ(H)=2H−1, now with q=2H−11. If 3|H, then 9|H and 10=1+9 is a proper-divisor representation. If 3∤H, H≡1 mod3 makes q divisible by 3, impossible since q≥H>1 and the equation requires H≥11. This argument also includes E=4 with 1+3 instead of 1+9.

In particular, if an odd E=10 least weird input has exactly one odd-height block and that block is a singleton, its cofactor is square. The general E=10 even-block output-parity bound places every even-height block below √N, and the preceding argument does the same for its singleton. Thus every block is sub-√N. E=10 inputs with multiple odd-height blocks or with a repeated odd-height block remain outside this reduction.
