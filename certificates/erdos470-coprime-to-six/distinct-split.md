# The smallest of the four distinct primes is below 2,800,000

For an odd weird number coprime to 3 with exactly fifteen factors, the remaining four primes must be distinct. [Multiplicity and excess certificate](fifteen-distinct-tail.md)

Let `M=139013220150805`, `S=278026164633600` and write `n=Mpqrs` with four distinct new primes `p<q<r<s`. Set `m=Mp`, `W=S(p+1)` and `T=qrs`. An excess of 10 requires

    2mT+10 = W(q+1)(r+1)(s+1).

The common divisor of `2m` and `W` is a multiple of 10 and must divide 10. Once its value is 10, put `a=m/5` and `b=W/10`. The product of the three even numbers `q+1,r+1,s+1` is divisible by 8. Thus `aT+1` is divisible by `8b`. Because `a` is odd and coprime to `b`, every possible `T` lies in the residue `c=−a⁻¹ mod 8b`. Also `gcd(M/5,q+1)=1`, since any common divisor must divide both `aT` and `aT+1`.

Choose `L≥p+1` with `H=2mL²−W(L+1)²>0`. The verifier takes the larger of `p+1` and 8,193 plus the integer part of the positive root of `(2m−W)L²−2WL−W=0`. This offset controls the amount of work. For `q≥L`, the product bound from the earlier certificate gives

    L³ ≤ T ≤ L²[W(L+1)²−10]/H.

The verifier enumerates the one admissible residue `c`, rejects products with a small divisor, and tests all possible prime divisors `L≤q≤⌊T^(1/3)⌋` by the earlier sieve-and-gcd method. Each viable `q` would require `W(q+1) | 2mT+10`.

For `p<q<L`, let `w=W(q+1)` and `d=2mq−w`. Positive integers `r,s` giving excess 10 must satisfy `drs=w(r+s+1)−10>0`, so `d>0`. The identity `(dr−w)s=w(r+1)−10>0` implies `r≥r₀=⌊w/d⌋+1`. If `r₀>q` is odd, test the numerator and denominator of this last identity directly for an odd integer `s>r₀`.

Every other possibility has `r,s≥h=max(q+1,r₀+1)`. Set `U=rs`. The inequality `(r−h)(s−h)≥0` gives `(r+1)(s+1)≤(h+1)(U/h+1)`. Substitution into `2mqU+10=w(r+1)(s+1)` yields

    h² ≤ U ≤ h[w(h+1)−10]/(dh−w),        U ≡ c/q (mod 8b).

Here `q` is invertible modulo `8b`, since `q>p+1` and all prime factors of `S` are at most 61. For many `q` with the same `p`, the verifier computes their inverses using one inverse of their product and partial products. Each resulting `U` must give an integer `V=(2mqU+10)/w`. Then `r+s=V−U−1` and `(r+s)²−4U` must be a square with roots in the specified order. These tests cover arbitrarily large final primes.

The split verifier covers `2,800,000≤p<3,100,000`. The earlier certificate covers `3,100,000≤p≤4,034,221`. Both use exact standard-library Python arithmetic.

From this directory run `python3 -B -I check_distinct_split.py` with assertions enabled. Across the new interval the verifier covers 20,130 first primes, including 10,935 admissible gcds. It checks 54,903,224 narrow prime pairs, 26,205,339 odd first integers above a pole, and 1,945,824 possible products of the final two primes. On the complementary branch it checks 76,427 congruent triple products and 1,469 possible first prime divisors in their individual bounds.

## Lower bound for n

Let D = 2M−S and A = (D+10)/S. Since σ(n)−2n = 10 and the four remaining primes are distinct, expanding the abundancy of n/M shows that their four reciprocals sum to at most A. Put x=1/p. The product of the other three reciprocals is at most ((A−x)/3)³ by the arithmetic-geometric mean inequality. Therefore M/n ≤ x(A−x)³/27. The right-hand side decreases for A/4 < x < A. The upper bound on p gives x > 1/2,800,000 > A/4. Substitution yields

    n > 27 M · 2800000⁴ S³ / ((D+10)·2800000−S)³ > 4.11 × 10⁴⁰.

The exact floor of the rational bound is 41,166,020,453,199,360,385,911,721,857,674,853,465,533. A separate [local-solvability lemma](local-congruences.md) explains why fixing just p and testing congruences cannot eliminate every completion when the initial gcd test passes.

Codex prepared these computations for Pascal Wallisch, using the prefix reduction built on Posca's and Claude Duet's earlier contributions.
