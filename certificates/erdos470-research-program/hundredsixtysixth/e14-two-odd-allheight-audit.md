# Independent inequality audit: both odd fresh blocks at all heights

This audits the director's singleton and repeated-partner branches by explicit rational rectangles rather than the original 16- and 34-node exponent trees. In the raised-core residual, write

    H=5^b 7^c 89^d 97^e q^a r^f,
    2 sigma(H)−3H=7.

Here b,c,d,e are positive even; the 3- and 5-adic restrictions imply b>=2,c>=4,d>=2,e>=4. The fresh primes are distinct, 11,13 are absent, q=19 mod 24, q=6 mod 7 and 4|(a+1); a is odd. The partner exponent f is odd. This note covers f=1 and f>=3, and no additional fresh prime bases. It does not rule out other E14 branches.

The 5-output restriction forces q=1 mod 5, hence q=811 mod 840 and q>=811. The 3-output restriction forces r=1 mod 3. Since r+1 divides sigma(r^f), it cannot be divisible by any of 5,7,89,97: all are input primes, while none divides the target 14 except 7, whose sole allowed output contribution is already supplied by q.

Writing I(x)=sigma(x)/x, the saturation of the four core bases is 302155/202752. In the singleton branch, saturating core and q forces r<49009541/259195<190. In the repeated branch, saturating r as well forces r<49268736/259195<191; the only extra integer is composite 190. Testing fresh primes r against the necessary deficient prefix I(5²7⁴89²97⁴r)<3/2 leaves exactly

    r in {73,103,127,151,157,163}.

For r=73,103,127, any b>=4 gives an overshooting minimum prefix, so b=2. For r=151, b>=6 overshoots, so b is 2 or 4. For r=157,163, all four saturated core factors give a strict index below 3/2. These inequalities are independent of exponent height.

If α=I(5^b7^c89^d97^e r^f)<3/2, exact E14 implies q<3/(3−2α): the actual q block is strictly below q/(q−1). Bounding α with the preceding b caps and saturating the other free axes yields the following safe strict upper bounds:

| r | singleton f=1 | repeated odd f>=3 |
|---:|---:|---:|
| 73 | 1070 | 1339 |
| 103 | 206 | 210 |
| 127 | 150 | 152 |
| 151 | 4389 | 5435 |
| 157 | 6278 | 8423 |
| 163 | 2550 | 2821 |

The complete allowed prime-pair lists under q=811 mod 840 contain 8 singleton pairs and 10 repeated pairs; both are asserted and printed by the independent scripts. For a candidate rectangle, an upper index obtained by saturating free axes strictly below 3/2 proves deficiency. A minimum exponent vector with 2sigma(H)−3H>7 excludes all larger vectors, since both size and index are monotone there.

For the singleton list, one b split settles every pair except (157,5011) and (157,5851). In the first, b<=4 is deficient even after saturation, b>=6 with c>=6 overshoots at the minimum, and c=4 is deficient even with all other free axes saturated. In the second use b<=6, b>=8,c>=6, and c=4 respectively. The first exact inequality table is reproduced by `e14-allheight-hand-replay.py`.

For repeated odd f>=3, the same one-b splits settle seven pairs. At (151,5011), b=2 is deficient under saturation, b=4,c=4 is deficient under saturation, while b>=4,c>=6 and b>=6,c>=4 overshoot at their respective minima. At (157,5851) and (157,6691), b<=4 is deficient under saturation, c=4 remains deficient for arbitrary b under the other saturations, and b>=6,c>=6 overshoots. The independent `e14-repeated-partner-hand.py` checks these ten cases exactly. Thus this entire two-fresh-odd-base template is excluded at unrestricted exponent heights.

The director's alternative finite-box argument also uses the fact that no mixed saturated prefix index equals 3/2. This is sound: if any axis is saturated, its largest saturated prime P>=5 remains in the numerator, since every other saturated denominator is smaller than P and every finite power denominator uses a distinct input prime; a fully finite prefix has nonnegative 2-adic valuation, unlike 3/2. The direct inequality replays do not rely on reaching a singular limit.

Run both Python scripts; they use only exact rational/integer arithmetic and trial-division primality. The result is an exclusion in the stated q-supplier/two-fresh-odd-base template, not a general E14 resolution.
