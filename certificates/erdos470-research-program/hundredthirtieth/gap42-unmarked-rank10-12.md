# Rank 10 with exponents 1 or 2: an exact directed-output obstruction

Consider the unmarked core W=45 and target E=42. With N=45V, all fresh bases >42, exact equality is

    13σ(V)−15V=7,                                         (1)

so I(V)>15/13. If it holds, 42 is a genuine missing proper-divisor sum and N is weird; no such V is exhibited. The director and Team Nonexistence are separately investigating other rank and exponent patterns.

There is no solution of (1) when V has exactly ten distinct prime bases and every exponent is 1 or 2. This is an all-height structural result, not an enumeration up to a prime cutoff.

First, σ(V)≡1 mod3 and is coprime to 5 and 7. Every singleton base is 1 mod3; every squared base is 2 mod3. If s is the number of singleton blocks, 2^s≡1 mod3, so s is even. The case s=0 makes V square and σ(V) odd, contradicting (1) mod2. The smallest bases compatible with these local conditions begin

    singleton: 43,61,67,73,103,127,151,157,163,193,
    square:    47,59,71,83,89,101,113,131,167,173.

The exact index is decreasing in the base. Taking the s cheapest singleton and 10−s cheapest square blocks, even while ignoring every cross-divisibility conflict, gives an upper bound below 15/13 for s=2,8,10. For s=6, the cheapest support contains both singleton 61 and square 47², but 61|σ(47²)=2257. As 61|V and 61∤7, equation (1) forbids this. If either 61 or 47² is omitted, the corresponding optimal replacement upper bound is already below 15/13. So s=6 is also impossible.

For s=4, omitting 47² again gives an upper bound below 15/13; hence 47² is mandatory and 61 is forbidden. Replacing any one of singleton 43,67,73, or any one of squared 47,59,71, by the next eligible base also drops the exact upper bound below 15/13. Thus these six blocks are mandatory. Let r be the fourth singleton. Optimistically using the three cheapest remaining square bases 83,89,101 gives

    r < 67692419405066682594993269216 /
        377111804598682974085243279 < 180.

The local conditions leave only r=103,127,151,157,163. For a prime output ℓ>7 dividing σ(V), (1) implies V≡−7/15 modℓ and ℓ∤V. Since the squareclass of V is 43·67·73·r, the necessary character is

    (−105·43·67·73·r / ℓ)=1.

The following mandatory prime outputs give value −1 instead:

| r | inert output ℓ | mandatory source |
|---:|---:|---|
| 103 | 37 | σ(73)=74 |
| 127 | 11 | σ(43)=44 |
| 151 | 11 | σ(43)=44 |
| 157 | 3541 | σ(59²)=3541 |
| 163 | 17 | σ(67)=68 |

All ℓ are prime and none divides 2·3·5·7. Hence s=4 is impossible as well. `gap42_unmarked_rank10_12.py` checks the exact fractions, mandatory-block comparisons, r bound, prime-output sources and characters. The character test uses individual output primes; an aggregate Jacobi symbol would not suffice.

The result leaves rank-10 exponent patterns containing a power ≥3, and all higher ranks, open. The director's and Team Nonexistence's independent rank-nine work is separate; no claimed conclusion here depends on a completed rank-nine enumeration.
