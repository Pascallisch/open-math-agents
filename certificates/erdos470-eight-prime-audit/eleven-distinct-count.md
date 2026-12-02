# Eleven total factors require at least nine distinct primes

If an odd weird number has eleven prime factors counted with multiplicity, at least nine of those primes must be distinct. This computational exclusion applies to numbers of every size. A subsequent traversal excludes exactly nine distinct primes as well. [At least ten distinct primes](eleven-nine-distinct.md) [Previous factor restrictions](ELEVEN.md)

Run `python3 -B -I check_eleven_eight_distinct.py` with Python 3.9 or newer and assertions enabled. The calculation applies the ordered prime-power traversal to the following complete list of possible starts.

* If 5 is absent, the previous calculation requires all eleven primes to be distinct. [5-free proof](eleven-no5-mixed.md)
* If 7 is absent, use the 22 possible ordered lists of the first five complete prime-power blocks. [7-free proof](eleven-no7.md)
* If 5 and 7 are both present, the first three blocks must be 3ᵃ, 5ᵇ, 7ᶜ, with a=1 or 2, b,c≥1, and a+b+c≤11. A seed consuming all eleven positions has size below Fang's bound. A proper seed must be deficient because a smaller weird proper divisor is excluded by the ten-factor theorem. [Exclusion of 27](eleven-27.md) · [Ten-factor theorem](TEN.md)

For each deficient seed the verifier generates every ordered list of positive exponents summing to the remaining number of positions with at most eight distinct primes overall. This gives 37 seed and exponent lists at four distinct primes, 90 at five, 163 at six, 223 at seven and 212 at eight, a total of 725. For each list it exhausts possible primes in increasing order. A prefix with divisor sum S, product m and deficit D=2m−S>0 can start an abundant continuation with h new distinct primes only at p<2hm/D. This follows from the strict upper bound (1−1/p)⁻ʰ for the multiplier of the abundancy. The fixed exponents yield a sharper bound by multiplying their exact finite geometric series evaluated at 1/p. [Ordered traversal and interleaving proof](ten-compositions.md)

Every positive even excess is eligible in this traversal. An odd number with eleven factors cannot be a square and therefore has even divisor sum. The check of smaller excesses uses the eleven-factor prime-prefix and terminal machinery, including Fang's upper bound when applicable. The interleaving bounds use the number of distinct remaining prime-power blocks. The separate size estimate used for Fang's bound counts the remaining prime factors with multiplicity. Final prime powers and distinct pairs are tested by their exact equations or by coverage of the excess by subsets of proper divisors. [Eleven-factor terminal estimates](eleven-no7.md)

The full replay checked 326,743 terminal intervals and 12,219 terminal excess equations. For a final prime power, it applied a scaled divisor profile 43,857 times and the full profile 11,765 times.

Codex prepared this certificate for Pascal Wallisch using the team's prime-power and divisor-subset verifiers, including Posca's squarefree investigations and Claude Duet's interval work. The seed count was also reproduced by enumerating cuts between prime factors to form ordered exponent lists.
