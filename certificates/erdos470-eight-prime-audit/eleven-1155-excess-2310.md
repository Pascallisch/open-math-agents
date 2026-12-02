# Excess 2310 in the eleven-factor 1155 case

Suppose an odd weird number `n` has eleven prime factors counted with multiplicity, is divisible by 1155, and satisfies `σ(n)−2n=2310`. Write `n=1155u`. Then at least one of 1153 and 1163 divides `u`, each occurs to exponent at most one, and all its other prime factors are at least 2311. The possibilities for its first prime `q≥2311` are bounded below.

| Prime factors of `u` below 2311 | Number of positions left | Necessary range for `q` |
| --- | ---: | --- |
| 1153 | 6 | 2311–2917 |
| 1163 | 6 | 2311–2903 |
| 1153 and 1163 | 5 | 2311–5333 |

The calculation below allows up to one repeated prime. A subsequent full check forces all seven primes to be distinct. [Squarefreeness](eleven-squarefree.md)

A subsequent exact continuation excluded the row containing both low primes. The two single-low-prime rows remain open. [Both-low exclusion](eleven-2310-both-low.md) Run `python3 -B -I check_eleven_1155_excess_2310.py` in this directory with Python 3.9 or later and assertions enabled. [Earlier factor and multiplicity restrictions](ELEVEN.md)

## The small divisors

All four primes of `1155=3·5·7·11` occur once. Its divisor sum is 2304. Every proper divisor of a putative eleven-factor odd weird number is deficient by the exclusion through ten factors. For every prime `p` of `u`, deficiency of `1155p` gives `2304(p+1)<2310p`, so `p≥389`. [Ten-factor exclusion](TEN.md)

The 16 divisors of 1155 all remain proper divisors of `n`. Their subset sums attain every integer from 0 through 2304 except `2, 1147, 1150, 1151, 1152, 1153, 1154, 1157, 2302`. For every prime `389≤p≤2310` except 1153 and 1163, these divisors represent `2310−p`. Adjoining `p` would represent the excess, and the complementary proper divisors would sum to `n`. Even allowing both 1153 and 1163 as single additional divisors leaves 2310 unattained. Every further divisor involving either prime is larger than 2310, as are all divisors involving primes at least 2311.

## Size bounds and the squared low primes

For a deficient fixed prefix `m` with `S=σ(m)`, let `v` be the product of the `r` remaining factors. Suppose `z₁,…,zᵣ₋₁` are respective lower bounds on its first `r−1` ordered factors. Put `K=∏zᵢ`, `J=∏(zᵢ+1)` and `H=2mK−SJ`. We have `σ(v)≤∏(p+1)`, counting repeated primes. At fixed product, replacing `x,y≥z` by `z,xy/z` increases `(x+1)(y+1)` by `(x−z)(y−z)/z`. Moving the surplus above the first `r−1` individual bounds into the last factor gives `σ(v)≤J(v/K+1)`. If `n=mv` is abundant and `H>0`, then `n<mSJK/H`. At excess 2310, Fang excludes every `n<10^28`. [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

If 1153 and 1163 are both absent, the first six factors of `u` dominate `2311,2311,2333,2339,2341,2347`, even allowing one repetition. The preceding inequality then bounds `n` by `6.980×10^27`. If exactly one of the low primes occurs and it is squared, the five remaining primes are distinct and at least 2311. The same bound is below `2.602×10^27` for `1153²` and `1.854×10^27` for `1163²`.

If both occur and one is squared, only four distinct primes at least 2311 remain. The verifier enumerates the first two using the abundance envelope and deficient-proper-prefix conditions, checks that the sieve covers each interval, and prunes whenever the size bound gives `n<10^28`. At the final prefix, with `D=2m−S`, the last two primes must satisfy `Dpq=S(p+q+1)−2310`. The exact integer-pair solver covered 17,995 equations for `1153²·1163` and 18,003 for `1153·1163²`. No integer pair in the required ranges attains the prescribed excess with `n≥10^28`. Applying the size bound beyond the endpoints in the table gives the stated caps. [Terminal-pair argument and solver](eleven-five-square.md)

## The remaining equation

Multiplicativity gives `384σ(u)=385(u+1)`. Conversely, any `u` with the stated factor pattern satisfying this equation yields an odd weird number `1155u`: its excess is 2310, and its complete set of divisors at most 2310 cannot represent that excess. Since `u` is coprime to 385, the equation also gives `gcd(u,σ(u))=1`. If `u` is squarefree, `128 | σ(u)` and `u≡−1 mod 49152`. With one repeated prime, five distinct primes occur singly and `32 | σ(u)`, giving `u≡−1 mod 12288`.

In the now-established squarefree case, the congruence can be strengthened to **u≡−1 modulo 294,912**. Since u≡−1 modulo 12, some tail prime is 3 modulo 4 and some tail prime is 2 modulo 3. The seven even successors therefore supply the factor 2⁸·3 in σ(u). The equation gives 384·2⁸·3=294,912 dividing u+1 because 385 is coprime to that modulus.

Squarefreeness also tests the remaining primes against 5, 7 and 11. Since gcd(384,385)=1, 385=5·7·11 divides σ(u)=∏(p+1). For each of 5, 7 and 11, some remaining prime must be congruent to −1 modulo that factor. The primes 1153 and 1163 supply none of these factors, since gcd(1154·1164,385)=1. Thus the required residues all occur among the primes at least 2311. One prime may supply more than one residue.

Codex prepared this checkpoint for Pascal Wallisch using the team's ten- and eleven-factor certificates and earlier divisor-subset work with Posca and Claude Duet.
