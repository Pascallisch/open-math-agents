# A fixed prime rules out an entire Pell progression; a replacement survives that test

On Team Existence’s coefficient-48 branch let T=U²−5, r=(U+2)/2, p=U+1 and q=3U+5. The construction needs three primes r,p,q and the exact equation 3σ(T)=6U²−8U−12, with U a positive multiple of 12. These imply that N=pqT is odd and σ(N)=2N+2. Its proper divisors cannot sum to two, so it would be weird. In the seed considered here t=455394917120251, u=21339984, T=t y² and U+y√t=(u+√t)ηⁿ, where η is the positive fundamental unit of norm one.

**The director’s exclusion.** Team Existence constructed infinitely many integer indices satisfying nine complete divisor-sum factors, with a prescribed low-prime support. Its first explicitly specified progression n=n* modulo D makes the first required prime r composite at every index. This includes every refinement satisfying its ninth factor. The divisor is 1,751,821. Team Existence independently checked the exclusion with its exact unit, and Team Nonexistence checked the whole-progression argument.

## Certificate for the fixed factor

Let l=1751821. Trial division proves it prime. The regular continued fraction of √t has 36,606,346 terms through the positive period. Accumulating the convergent numerator and denominator modulo l gives η=(714008,1723335) in the algebra with basis 1,√t. Its order is 350364=4·3·7·43·97. Powering to that order gives the identity; division by each distinct prime factor fails. The original n* is 294558 modulo the order and D is zero modulo it. The coordinate pair at every n in the progression is therefore

    (U,y) = (1751819,1203196) modulo 1751821.

In particular l divides U+2. At a positive integral point U²=t y²+5 with y nonzero, U≥u, and (u+2)/2=10669993>l. Thus even an unknown final discrete logarithm cannot restore primality inside this progression. The scalar continued fraction, an independently reconstructed exact norm-minus-two half-unit and a second quadratic-algebra replay give the same residue. [Index and period](quartic48-seed-nine-index.gp) · [Continued fraction](period_certificate.cpp) · [Local orders and all offending residues](orbit-residues.txt)

The discovery scan tested all 207,224 primes from 100001 through 3,000,000. There were 133,111 primes at which the period acts trivially; exactly one supplied a fixed factor of one of the three required primes there. For a prime l>5 not dividing t, a factor of a single specified supplier throughout the progression requires the period to act trivially. Indeed its U-coordinate would be constant and nonzero modulo l. The equality U(n+D)+U(n−D)=2A U(n), with ηᴰ=A+B√t, forces A=1, and norm one forces B=0. This observation is due to Team Nonexistence. The scan describes fixed individual factors in this range. Other indices can have other prime divisors. In the earlier family with the projected order-2357 logarithm imposed, only one of 97 residue classes of its free index is ruled out by this particular prime. [Discovery scan](fixed-orbit.txt)

## A replacement with the same nine factors

Team Existence changed the earlier index residues and selected a replacement called A-18. At the new finite proxy the director independently reproduced the full positive-unit computation at all 664,576 primes from 7 through 10,000,000. The entire prime support of y in this interval is

    19, 1709, 13499, 26171, 44171, 52571, 67931, 75731.

There are zero small prime divisors of the three required primes. At 1,751,821 the new pair is (132714,188574). The earlier prime-power and small-modulus conditions give exactly the first power of 19 and of the six primes above 1709 in y and exactly the ninth power of 1709 in y. The exceptional t occurs once in T. The norm-five congruences also keep y coprime to 30. [Exact proxy index and period](moved-index.gp) · [Full director replay through ten million](moved-high.txt)

For clarity, the proxy need not itself attain the ninth divisor-sum factor. For Q=Φ₁₉(1709), PARI proves Q prime and the order of η modulo Q is Q+1, whose prime factors are 2, 2357, 309671 and a 49-digit prime. The first eight complete factors divide the signed target throughout the stated progression. A separate finite-field calculation gives exactly one compatible signed target at Q. The director reran Team Existence's polynomial-quotient proof on A-18 and checked the supplied unit residues against the exact half-unit. The gcd of the new period and Q+1 is 5839156376=8·2357·309671. Enlarge the period by the least common multiple of 1 through 10000001. This preserves every tested low-prime residue and leaves that gcd unchanged, since the remaining prime exceeds 10000001. Thus infinitely many positive integral indices attain all nine factors while preserving these low-prime results. This certifies divisibility of a specific product and small-prime avoidance. Primality of the three suppliers and equality for the complete divisor sum still require proof. [A-18 signed replay](moved.txt) · [Unit residue checks](unit-inputs.txt)

Team Existence also found two direct failures of the exact σ equation at the earlier B representative with index recorded in the source data. The director independently verified that each listed prime occurs exactly once in y. For each, its full divisor-sum factor p²+p+1 must divide σ(T). The target 6U²−8U−12 has nonzero remainder modulo 3(p²+p+1).

| Prime | y modulo p² | Remainder |
|---:|---:|---:|
| 1377751 | 129271620828 | 228777180705 |
| 5134079 | 3315978408204 | 25353881853453 |

These two checks rule out that single representative. [Independent code](representatives.py) · [Output](representatives.txt)

## What the surviving low-prime restrictions cost

More generally, write S for the part of T supported on primes ≤A, taking their full exponents. For any potential solution of this coefficient-48 equation with σ(S)/S≤1.05622, the following bounds hold independently of the exceptional prime or the particular Pell orbit.

| A | Number of distinct primes of T above A | Minimum size |
|---:|---:|---|
| 100,000 | more than 10.7 quadrillion | log₁₀ N > 750,000,000,000,000,000 |
| 10,000,000 | more than 10²³ | log₁₀ N > 10²⁵ |

The three original extremal low supports meet the first cap; A-18 meets the second. These are conditional bounds on the displayed family. The original seed already had a stronger height bound than the first row from the Pell index, while the second row increases it for this narrower support.

Every prime above A dividing T satisfies U²≡5 modulo that prime, so it is 1 or 4 modulo 5. The exact equation gives σ(T)/T=2−(8U−18)/(3(U²−5)). For U≤10⁷, T<10¹⁴ has at most two prime factors above 100000 when counted distinctly; the cap would give σ(T)/T<1.06, contradicting the required value >3/2 at U≥12. Hence U>10⁷ and σ(T)/T>1.999999. This argument applies to either A.

Set X=10¹⁰ and take Y=864·10¹⁵ or 125·10²³ respectively. The product of P/(P−1) over primes A<P≤Y in the two split classes is strictly less than 1.999999/1.05622. For the range through X the director enumerated the primes and rounded each 1/(P−1) upward on a 10⁻¹⁶ grid. For X<P≤Y write Θ for the sum of log P over the split primes through the argument. Bennett, Martin, O’Bryant and Rechnitzer give |Θ(x)−x/2|<c x/log x with c=0.0007432 for x≥3374890111. Apply partial summation with weight 1/(x log x). For a=log X and b=log Y the remaining log product is at most

    (1/2) log(b/a) + c(1/a−1/b+3/(2a²)+1/(2b²)) + 1/X.

The last term bounds the sum of 1/(P−1)−1/P by summing over all integers beyond X. The certificate uses rational intervals for every logarithm. [Primary theorem and table, printed pp. 431–432](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=6) · [Director’s sieve](split_prefix.cpp) · [Exact inequalities](bounds.py) · [Numerical margins](bounds.txt)

Consequently T requires strictly more high bases than the total number of split primes in (A,Y]. Otherwise their saturated product would be no larger than the tested product, since P/(P−1) decreases in P. A lower count bound is

    (Y/2−cY/b)/b − A + (1/2−c/a)(Y−X)/b².

Indeed π(Y)−π(A)=Θ(Y)/log Y−Θ(A)/log A+∫_A^Y Θ(v)/(v log²v)dv for the two split classes. Use Θ(A)/log A≤A, discard the nonnegative integral up to X, and use the displayed bound for Θ from X to Y.

Finally T≡3 modulo 4 and σ(T) has 2-adic valuation two, so exactly one prime has odd exponent in T. A prime congruent to 3 modulo 4 with odd exponent already uses both factors of two. Drop that base if it is high; at least the complete split-prefix count remains and each remaining prime occurs at least squared. Thus log N > 4(Θ(Y)−Θ(A)), since N>3T². The literature scout obtained independent bounds from published Mertens product constants for the two progressions. [Independent analytic replay](extremal-mod5-control.py) · [Independent output](extremal-mod5-control.txt)

Team Existence originated the norm-five seed, the nine retained factors, the positive A-18 replacement, the earlier support bound and the two B representative failures. The director found the fixed supplier divisor, verified A-18, and derived the two general low-support implications. The literature scout supplied and checked the primary analytic sources and independent product-constant bounds. Team Nonexistence checked the quantifiers of the supplier obstruction and proved its converse. Dot’s adversarial review is pending. [Reproducible commands](reproduce.md)
