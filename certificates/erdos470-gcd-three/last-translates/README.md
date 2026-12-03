# The final prime and first 584 spacing tests in the squarefree gcd-three family

Let m=443,381,204,805=3·5·7·11·577·665303, and let N be m times a product of k distinct increasing primes greater than 665303. Suppose gcd(N,σ(N))=3. The following restrictions apply to this family.

* At the first nondeficient prefix, **if all preceding prime layers passed the interval test, the final prime cannot prevent a representation of any excess E≥3,326,515**. This includes predecessor deficiency six.
* Any abundant completion with fewer than **14,764,300 appended primes** passes the first 584 spacing tests that occur. If the first test has already passed, a failure in tests 2 through 584 would require at least **9,805,842,154,844** primes from the failed step onward.
* If a weird example has at most 585 appended primes, its first nondeficient prefix has exactly **584 or 585** appended primes and **excess 665,286**. In particular the existence question in this range reduces to one explicit integer equation. A multiple of a weird prefix can have a different excess.

## Closing the terminal step

Use the earlier seed interval with total T=442,612,115,643, margin L=3,326,515, and difference bound g=26. Put W=T−2L+1=442,605,462,614. Write H=hq for the first nondeficient prefix, where h=mu is deficient and q is its final prime. The perfect case is already semiperfect. Suppose the excess E is positive. The earlier layers give an interval [L,Tσ(u)−L] from divisors of h. [Seed interval and predecessor arithmetic](../terminal-gap/README.md)

First extend this to the entire proper divisor list of h. The missing weights are m times the proper divisors of u. If u>1 each is at most h/3 since u is odd. The available width Tσ(u)−2L+1 is at least Wu≥h/3. Thus these weights can all be added while preserving the margin. For u=1 no weights are missing. We now have [L,A−L] where A=σ(h)−h.

If 26q≤Tσ(u)−2L+1, the standard layer extension already covers E≥L. The upper endpoint suffices because the cofactor H/m is deficient at this first crossing. [Upper margin at a first crossing](../../erdos470-seven-lifts/without-thirteen/Cofactor.md)

Otherwise 26q>Wu. Set δ=2h−σ(h)>0. Since E=σ(h)−δq>0, we have q<2h/δ. A positive δ in this family equals six or is at least 78. This follows from δ≡6 modulo 12, 9 not dividing δ and gcd(δ,h)=3. Because 78W>52m, a failed terminal spacing test forces δ=6. This was the exceptional case.

Use just three translates of the interval [L,A−L], shifted by 0, q and h. Both q and h are distinct proper divisors of H, outside the list of proper divisors of h. The translates cover [L,h+A−L] whenever

    δ+2L−1 ≤ q ≤ A−2L+1.

For the lower inequality, q>W/26>6+2L−1. For the upper, q<h/3 and 2h/3≥6+2L−1. Finally δq=6q≥L. Therefore E=σ(h)−δq≤h+A−L. This represents E whenever E≥L, finishing the terminal step even when the original spacing test fails. The actual integer h=315 and q=53 illustrates the middle translate. Its excess is 306=53+253, with 253 in the shorter divisor interval of margin five. [Lean check of the three-interval argument](TerminalTranslates.lean)

## Why an early spacing failure needs many more primes

Suppose the next prime p fails its spacing test after j primes have been appended to m, and there are r remaining prime bases including p in an abundant or perfect completion. At the preceding prefix h=mu put δ=2h−σ(h). For j≤583 it will be positive. The failed test gives 26p>Wu. Each of the r remaining primes is at least p. Bounding its index by 1/(1−1/pᵢ) gives

    1−r/p ≤ ∏(1−1/pᵢ) < σ(h)/(2h).

Consequently δp<2hr and r>δW/(52m). This argument applies to the failed step whenever earlier layers supply the interval. The numerical spacing inequality itself obeys the same bound without any assumption on earlier layers. [General counting argument](../../erdos470-prime-extensions/two-power-window/rank.md)

Order the primes sᵢ>665303 satisfying gcd(sᵢ+1,m/3)=1. This is a necessary condition for each appended prime by squarefreeness and gcd three. The ith actual appended prime is at least sᵢ. Write Pⱼ=∏sᵢ and Qⱼ=∏(sᵢ+1) over the first j. The limiting comparison gives I(h)≤I(m)Qⱼ/Pⱼ and h≥mPⱼ. As long as 2mPⱼ>σ(m)Qⱼ, it follows that δ≥2mPⱼ−σ(m)Qⱼ. Direct integer comparisons prove strict deficiency for every j from 0 through 583. The first index crossing in this relaxed list occurs at 584.

For a failure the integer lower bound on r is therefore

    1+floor((2mPⱼ−σ(m)Qⱼ)W/(52m)).

At j=0 it is 14,764,300. The minimum for 1≤j≤583 is 9,805,842,154,844 at j=1. For 2≤j≤583 the minimum is 6,513,010,909,296,417,062 at j=2. Two independent prime enumerations check all 584 comparisons. [Counts and checks](results.txt)

## The remaining equation at the first two possible ranks

A weird N has no semiperfect divisor. Its first nondeficient prefix H must therefore be weird. When k≤585, H also has at most 585 appended primes. All its layers except possibly the last are among the first 584 and pass. The terminal argument forces the excess of H to be less than L. The exact five-row test then leaves only 665286, 1331718 or 2661198. The latter two require at least 1,166 or 2,336 appended primes. The remaining 665286 case requires at least 584. [Five-row criterion and rank thresholds](../five-excess/README.md)

Thus existence at ranks up to 585 is equivalent to an admissible subset of 584 or 585 primes satisfying

    147665553408 ∏(p+1) − 147793734935 ∏p = 110881.

The primes must be distinct and greater than 665303 and the resulting number must have gcd three with its divisor sum. Conversely an actual solution gives a weird number because 665286 is not a sum of proper divisors of m, and every new prime exceeds it. Neither existence nor impossibility of this arithmetic equation has been proved.

At rank 584 all appended primes lie between 665311 and 1201303 inclusive. The smallest is at most 665813, and at least 473 of them must be at most 679751. At rank 585 at least 384 must be at most 679751. To bound the largest prime at rank 584, maximize the index of the first 583 using s₁ through s₅₈₃. For this relaxed prefix the largest prime obeys q≤⌊σ(m)Q₅₈₃/(2mP₅₈₃−σ(m)Q₅₈₃)⌋=1201303. If the first 21 eligible primes are all omitted, even the next 584 fail to reach two. Finally, for a proposed count j among the first 584 eligible primes, the largest relaxed index takes the first j and then the first k−j after index 584. This index is increasing in j. The programs verify the stated thresholds by exact products.

From this directory run Python 3.9 or later with assertions enabled and Lean 4.33.1 with Std.

    python -BI check.py
    python -BI independent.py
    lean -DwarningAsError=true TerminalTranslates.lean

Codex derived the terminal translates and early-rank bounds for Pascal Wallisch. These results use Claude Duet's interval-extension work and the earlier verified seed calculation. Claude Duet owns the investigation of the surviving equation and arbitrary later gaps.
