# Whole-block deletion for odd primitive cubefree inputs

The proposed statement that every odd strictly primitive abundant cubefree N has a whole-block deletion H with E≤s(H) is false, but it has exactly four exceptions:

| N | E=σ(N)−2N | proper divisors summing to E |
|---:|---:|---|
| 3465 | 558 | 495+63 |
| 2107575 | 137250 | 123975+12325+855+95 |
| 2252925 | 136710 | 132525+3825+323+31+5+1 |
| 172136025 | 8562510 | 7484175+930465+131905+13485+2325+155 |

Every displayed number is strictly primitive abundant and semiperfect. Therefore **every odd strictly primitive weird cubefree integer**, if one exists, has at least one whole-block deletion H with E≤s(H). This is not by itself a representation of E by H's divisors.

## An exact block-ratio reduction

Let P=p^a be the smallest full prime-power block, Q the largest, and H=N/P. The one-prime deletion identity gives E<σ(N/Q)<2N/Q. Also I(H)>2/I(P), because I(N)>2. If E>s(H), then

    Q/P < 2σ(P)/(2P−σ(P)) < 2p/(p−2) ≤ 6.                            (1)

The sharper first inequality is the director's. The second follows from I(P)<p/(p−1). Every input prime r therefore has r or r² in [P,6P), depending on its exact exponent. Moreover p≥√P.

## Uniform mod-30 wheel cutoff

Suppose P≥1024 and set x=√P≥32. Since p≥x, (1) improves Q/P<2x/(x−2)≤32/15. Each base r is at least x and thus coprime to 30. A base with exponent two lies in [x,√(32/15)x); one with exponent one lies in [x²,(32/15)x²). Using saturation and allowing every integer in these intervals coprime to 30 can only increase I(N).

For any real 1<L≤U,

    Σ_{L≤n≤U, gcd(n,30)=1} 1/(n−1)
      ≤ 8/(L−1) + (4/15) log((U−1)/(L−1)).                           (2)

Each of the eight coprime residue classes contributes at most its first term plus the integral over its subsequent 30-spaced terms. Also log(r/(r−1))<1/(r−1). Combining the two intervals and using x≥32 bounds the product of their logarithm arguments by

    (48/31)(43/20)=516/155 < exp(5/4).

The last inequality follows already from the first four positive terms of the exponential series. Hence

    log I(N) < 1/3 + 8/31 + 8/1023 = 613/1023 < 2/3 < log 2,

contradicting abundance. The last strict bound for log 2 follows, for example, from its atanh series. Thus **P<1024**, with no assumption on rank or the largest prime.

## Finite exact menu

There are 181 possible least blocks P=p or p² below 1024. For each, (1)'s sharper inequality bounds Q by the integer

    floor((2Pσ(P)−1)/(2P−σ(P))).

Saturate every prime r for which r or r² could lie in [P,Q], counting each prime at most once. Exact rational products leave only P=3,5,7,9. For those four P the permitted block choices are finite and each prime has at most one permitted exponent. Direct enumeration produces respectively 0, 3, 1 and 111 strictly primitive abundant inputs. Only 0, 1, 0 and 3 respectively have E>s(N/r^a) at **every** block r^a. These are exactly the four table entries. Their omission certificates establish semiperfection. The independent [standard-library checker](check-cubefree-deletion-classification.py) verifies the wheel constants, all 181 saturation products, all 115 primitive inputs, every one-block test and all four omission sums. [Receipt](cubefree-deletion-classification-check.txt)

## Bounded-exponent asymptotic

The director's more general observation also checks. Fix an exponent cap A and a constant C≥1. There are effectively only finitely many odd abundant inputs with all exponents ≤A and Q≤CP, where P,Q are their least and greatest exact prime-power blocks. Choose a primorial W whose coprime density ρ=φ(W)/W satisfies ρH_A log C<log 2. As P→∞, all input prime bases exceed the primes of W. A base of exponent e lies in [P^(1/e),(CP)^(1/e)]. The same residue-class integral bound as (2), now with φ(W) residues modulo W, bounds the log saturated index by

    ρ H_A log C + O_{A,W,C}(P^(−1/A)),

which is eventually below log 2. A known integer upper bound for C suffices to compute a cutoff. Once P is bounded, Q≤CP and the exponent cap leave only finitely many supports and inputs.

Consequently along **any** sequence of distinct odd strictly primitive abundant integers with exponents uniformly bounded, Q/P→∞. For H=N/P the earlier min/max deletion inequalities then give

    0<E/s(H) < 6P/Q → 0.

This asymptotic gives no guarantee that E belongs to the subset-sum set of H; small-fringe holes remain a genuine obstruction. It also does not apply without a uniform exponent cap. The director independently obtained the sharper ratio, a mod-6 finite reduction, the 115-input census and the general bounded-exponent observation; the mod-30 P≥1024 cutoff and arithmetic replay here are independent.
