# Seven distinct prime factors for odd integers coprime to three

Every odd weird number coprime to three has at least **eight distinct prime factors**. This statement allows arbitrary positive exponents, arbitrary positive excess, and arbitrary size. Two independent enumerations certify semiperfectness of the same 229 primitive nondeficient divisors.

For every prime p and finite positive exponent a, the abundancy ratio σ(pᵃ)/pᵃ is strictly less than p/(p−1). On the six smallest allowed primes the product of these upper bounds is 323323/165888<2. For seven bases, enumerating in increasing order and testing the upper bound for the remaining factors produces just four possible supports. They all begin 5, 7, 11, 13, 17, 19. The seventh prime is 23, 29, 31, or 37.

Write E=σ(n)−2n. A representation of E by distinct proper divisors of an abundant n leaves complementary proper divisors with sum n. A multiple of a semiperfect m is semiperfect, since multiplying each divisor in a representation of m by n/m gives distinct proper divisors of n. These two observations allow whole regions of an exponent lattice to be certified at once.

## Exponent boxes

For each base, choose either a fixed exponent or a lower bound on a free exponent. If the smallest corner is nondeficient, reduce its exponents as far as nondeficiency permits and check the resulting divisor for semiperfectness. Every member of the box is then semiperfect. If replacing each free prime-power abundancy by p/(p−1) leaves the upper bound below two, the entire box is deficient. Otherwise split a free exponent into its present value or all higher values. Choosing the largest relative gap refines every exponent that stays free on an infinite branch. The limiting abundancy on such a branch cannot equal two, since the largest unbounded odd prime divides the limiting numerator and does not divide the denominator. Thus every branch terminates. The program found 229 nondeficient corners and certified 229 distinct cores, using 1,016 exponent boxes in total.

    python3 -IB unrestricted_boxes.py 7

## Independent cover by multiples

A second program searches *upper* boxes whose coordinates are either finite exponent limits or infinity. A box is closed if its largest possible abundancy is at most two. In an unclosed box it obtains a concrete nondeficient exponent vector by raising the unbounded coordinates together, then trims each exponent in reverse prime order while preserving nondeficiency. It reconstructs a list of distinct proper divisors summing to the resulting excess, and checks each divisor against the actual integer. If this certified divisor has exponent vector v, its multiples are covered. All other points in the box have at least one exponent at most vᵢ−1. Recursing on those smaller upper boxes covers the complement. The computation reports every semiperfect divisor needed for this cover in its counts.

    python3 -IB cover_seven.py

| Seventh prime | Semiperfect cores | Upper boxes visited |
| --- | ---: | ---: |
| 23 | 44 | 1,184 |
| 29 | 82 | 1,473 |
| 31 | 55 | 655 |
| 37 | 48 | 823 |

The largest certified core is 21,526,530,767,769,616,227,341,527,825. Codex performed the enumerations for Pascal Wallisch. Numbers divisible by three and 3-free numbers with more distinct primes remain possible.
