# Six-prime two-exterior residuals: independent all-height replay

Assume the already-established reduction leaves the two core shapes

  y₁=3⁷·7³·19³·13⁴,
  y₂(b)=3⁹·7³·19²·13ᵇ, b≥4 even,

and that a weird N has N=yp^a q^c, 524309≤p<q prime, a,c≥1 and excess E∈{6,18}. The independent integer receipts below eliminate both shapes at all heights. This is conditional on the cited residual reduction and the one-exterior semiperfect theorem; it is not a standalone classification of all six-prime numbers. No least-example hypothesis is used.

The first attachments yp^a must be deficient: a nondeficient number with only one prime above 31 is semiperfect by the prior theorem and semiperfectness propagates. When c≥2, yp^a q must also be deficient: if perfect it is semiperfect; if abundant, its positive excess grows to at least q>18 when multiplied to the final N. These are the only predecessor assumptions used.

## General exact inequalities

Write S=σ(y), D=2y−S>0. Saturating both exterior blocks and using q>p gives

  2 < (S/y)(p/(p−1))²,
  Dp²−4yp+2y < 0.

This bounds the smaller prime p. For any deficient H with SH=σ(H), DH=2H−SH>0, if q is repeated then predecessor deficiency and final abundance force

  SH/DH < q < 2H/DH.

Thus q=floor(2H/DH), unless the upper endpoint is an integer, in which case there is no integer q. When q is a singleton the exact equation gives q=(SH−E)/DH. For repeated q, E(Hq²)>18 excludes all larger q powers because the divisor index increases with multiplication.

For a lower prefix H0 dividing H, its own excess bound gives the more general necessary inequality

  q ≥ ceil((σ(H0)−18)/(2H0−σ(H0))).

Indeed, below that bound E(H0 q^c)>18, and the excess of a multiple of an abundant integer is at least the corresponding multiplier times its excess. An upper index bound U_H<2 gives q<2/(2−U_H) by saturating the final q-block. These bounds require no primality check on q.

## Fixed core y₁

Here y=146952546135759, S=293904846080000 and D=246191518. The saturation quadratic gives p≤2387612. `six_fixed_all_exponents.py` sieves all 132063 primes in the required p interval. For a=1 and a=2, respectively 49110 first attachments are nondeficient; in each remaining 82953 cells the singleton q equation has no integral q>p, while the forced repeated-q candidate has E(yp^a q²)>18.

For a≥3 use H0=yp³ and saturate p in the upper bound. Exactly 49110 first attachments are nondeficient and all remaining 82953 q-bands contain exactly one integer. Of these 41355 are even, and for each of the 41598 odd q, saturation in p with q¹ is still deficient while E(yp³q²)>18. Thus all exterior exponents are excluded. The script intentionally does not require the surviving q values to be prime.

## Variable core y₂(b)

`six_variable_exact.py` applies the same independent test to each b=4,6,…,20. There are no failures. The b=8, a≥3 band for p=1276543 contains two integers 530671216028 and 530671216029; the first is even and the second divisible by 3, so neither is an exterior prime. Every other retained odd candidate is likewise rejected by an exact saturated-singleton or first-repeated-prefix inequality. The director separately observed the stronger gcd obstruction for b=8; the replay does not rely on it.

For every even b≥22, `six_variable_tail.py` takes y₂(22) as the lower prefix and bounds the core index above by saturating the 13-block, i.e. replacing its factor by 13/12. It partitions a=1, a=2, and a≥3, saturating p also in the last class. The exact saturation quadratic and its positive derivative show p<2600000. Of the 143298 primes in range, 54984 first floor attachments are nondeficient in each class; all 88314 remaining bands in each class contain one integer q. After excluding q divisible by 2,3,5,7,11,13,19, respectively 15998,15923,15922 integer candidates remain. Every one is rejected: its q¹ upper index is deficient or its floor excess exceeds 18, and its q² floor excess exceeds 18. No complete factorization or exterior-prime test is required.

Reproduce with `python3 six_fixed_all_exponents.py`, `python3 six_variable_exact.py`, and `python3 six_variable_tail.py` in this directory. All calculations are Python standard-library integers and an exact sieve. These receipts establish the local elimination independently of the director's interval implementation, subject to the stated prior reductions.
