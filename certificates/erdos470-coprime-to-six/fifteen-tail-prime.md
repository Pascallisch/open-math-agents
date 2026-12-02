# The first of the last four prime factors

For an odd weird number coprime to 3 with fifteen factors, let p be the twelfth prime factor in sorted order. If the four remaining factors are distinct, 1,008,563 ≤ p < 3,100,000. If one repeats, 1,008,563 ≤ p < 1,300,000. These restrictions build on the [eleven fixed factors and the excess-10 reduction](fifteen-prefixes.md).

The later checks [exclude both repeated-prime patterns](fifteen-distinct-tail.md) and [lower the distinct-prime cutoff to 2,015,000](distinct-bridge.md).

## Four distinct primes

For the fixed core `M=139013220150805` with `S=σ(M)=278026164633600`, write `n=Mpqrs`, where `p<q<r<s` are four new primes, and put `T=qrs`, `m=Mp`, `W=S(p+1)`. An excess of 10 requires

    2mT + 10 = W(q+1)(r+1)(s+1).

The common divisor of `2m` and `W` is a multiple of 10 and must divide 10. If it equals 10, the product `T` lies in one residue class modulo `W/10`, namely `−(2m/10)⁻¹`.

For real numbers `x,y≥p`, the inequality `(x−p)(y−p)≥0` gives `(x+1)(y+1)≤(p+1)(xy/p+1)`. Apply this twice to see that `(q+1)(r+1)(s+1)≤(p+1)²(T/p²+1)`. Thus, with `H=2mp²−W(p+1)²>0`,

    (p+1)³ ≤ T ≤ p²[W(p+1)²−10]/H.

With four primes remaining, abundance and Bernoulli’s inequality require `p+1 < 8M/(2M−S)`. In particular `p≤4,034,221`. For `3,100,000≤p≤4,034,221`, 61,924 primes yield 33,715 admissible gcds and 23,936 integer products. Trial division by primes at most 200 leaves 9,655. Any qualifying product must have a prime divisor `p<q≤⌊T^(1/3)⌋`. The verifier sieves this range. For efficiency, it groups the primes in blocks and takes the gcd of each block's product with the product of all surviving `T`. Every prime dividing a possible `T` divides its block's gcd. Of the resulting 509 primes, exactly 211 triples `(p,T,q)` also meet the individual interval bound and `q | T`. In every case `W(q+1)` fails to divide `2mT+10`.

Run `python3 check_distinct_range.py` with assertions enabled. The sieve, gcds and final divisibility checks use only standard Python integer arithmetic.

## Three distinct primes

Assume an odd weird number coprime to 3 has exactly fifteen prime factors counted with multiplicity and satisfies σ(n)−2n=10. Let

    B = 5·7·11·13²·17·19·23·29·47·211.

If n = Bpqr² or Bpq²r with primes 211 < p < q < r, then **p < 1,300,000**. The usual proper-prefix deficiency test also gives p ≥ 1,008,563. These conditions concern only the two displayed multiplicity patterns. The previously established fourteen-factor exclusion is used throughout to infer that every proper divisor of n is deficient. Indeed, an abundant proper divisor must be semiperfect and its multiples are semiperfect. A perfect proper divisor also makes n semiperfect.

Run the following command from this directory with Python 3.9 or newer and assertions enabled. It uses only the project's divisor-sum and prime-sieve helpers.

    python3 check_mixed_range.py

The five consecutive ranges can be replayed independently by passing their inclusive endpoints as two arguments. The split points are 1,300,000, 1,500,000, 1,750,000, 1,900,000, and 2,020,000. The final inclusive endpoint used by the verifier is 3,025,666. The recorded aggregate checks cover 64,664 viable choices of p, 18,652,935 direct prime tests, 2,207,830,570 candidate cofactor products before the modular sieve and 911,825 quartics after sieving.

### Bounds and integer tests

The three distinct prime powers after B have total abundancy strictly less than (p/(p−1))³ < p/(p−3), hence p < 6B/(2B−σ(B)). Set M=Bp. The gcd of σ(B) and 2B is 10, so an excess-10 completion must have gcd(σ(M),2M)=10. Write a=M/5, z=σ(M)/10 and D=a−z. Denote the two remaining primes by b<c, in either multiplicity order.

The deficiency of Mb puts b above z/D. The two remaining prime powers have total abundancy less than (b/(b−1))² < b/(b−2), so b < 2a/D. The algorithm divides that finite b interval into two pieces. Its choice of splitting point affects runtime only.

For the earlier part, consider each prime b. Put w=z(b+1) and d=Db−z>0. For b²c, the only possible c is (wb+z−1)/(db−z), with positive denominator. For bc², deficiency of Mbc and the bound σ(c²)/c² < c/(c−1) force c=⌊w/d⌋+1. Substitution tests both integer equations exactly.

For the later part, let L denote the first b and U=⌊2a/D⌋. Here DL>a. The separate prime-power abundancy bounds imply c<a(b−1)/(Db−a). This decreases with b, so the code obtains an upper bound V valid for every c in this part.

Write the remaining cofactor as T=t²u. Both primes are at least L. Then L³≤T≤UV² and σ(T)=(aT+1)/z, implying T≡−a⁻¹ modulo z. Put H=σ(T)−T−1. Direct expansion gives H=(t+1)(t+u), so t must be an integer root of

    t⁴+t³−Ht²+T(t+1) = 0.

The sieve retains the residue classes modulo small primes that allow a nonzero t and nonzero T. All possible t and u exceed the sieving primes. On the retained products it checks both sides of the minimum of t²+t+T/t+T/t². That function is strictly convex for t>0. Binary searches on each side of the discrete minimum and a check of the adjacent integer find every possible positive integer root in [L, ⌊√(T/L)⌋]. In fact adjacent integers cannot tie here. Equality would give T(t²+3t+1)=2t²(t+1)³, but the coefficient of T is coprime to t(t+1) and exceeds two. A root must also have t² dividing T, and T/t² must be at least L and distinct from t. No possible completion passes.

Codex derived and replayed this bound in Pascal's Erdős 470(i) research workspace.
