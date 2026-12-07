# A fixed odd core cannot become weird with one new square and one new singleton

On the specified core H=Vx of the [all-height prefix theorem](physical-core-all-heights.md), let the exponents of V be fixed, H_b=Vx^b (b≥1), and let the two fresh odd primes be y and z. There is **no** integer H_b y²z of actual excess 630 or 942, regardless of the order of y and z. Therefore no odd weird multiple of H has exactly those two exterior exponents. The earlier theorem already rules out increasing a V-height in any weird multiple.

The numbers with these actual positive excesses, at potentially unrestricted bases, require a clarification. The necessary large-base bounds used below were originally proved for weird multiples. On these exact two targets they also follow directly. For any new prime p≤floor(T_b)−1, E(H_b p)=d_b(T_b−1−p)>954, with notation below; passing to any multiple increases any positive excess by at least its multiplier. The floor itself is composite. Thus both new primes exceed T_b and the fourteen low divisors persist. Equivalently any such exact candidate is then weird by the low-divisor check. This justifies applying the bounds before checking the equality.

Write A=σ(H_b), d_b=2H_b−A, T_b=2H_b/d_b and U=100088415978312721. For r=min(y,z), s=max(y,z), saturation gives r<2U and s<T_b(r−1)/(r−T_b)<2U²/(r−T_b), with r−T_b>2/5. Thus L=y²z obeys L<20U⁴ if y=r and L<50U⁵ if y=s. The exponent b does not enter either upper bound.

From the actual E and σ(x^b) dividing x^(b+1)−1 it follows that σ(x^b) divides 2VL+xE. At b≥10 the left side exceeds 2V·50U⁵+x·942, ruling out both orderings. For b=1,…,9 put g=gcd(2H_b,A). If g does not divide E there is no solution. Otherwise put M=A/g and let C be the least nonnegative solution of 2H_b C≡−E mod A. Under the upper bounds, L=C+kM for a nonnegative k, and finite exact arithmetic leaves only five cases, tabulated below. C is computed separately for each (b,E).

## Coverage of every integer in each surviving case

Set t=floor(T_b), and choose a positive cutoff Z. In the near interval t+1≤r≤t+Z, if y=r, put v=A(y²+y+1). The physical equality gives the unique possible z=(v−E)/(2H_b y²−v). The entire interval gives no positive-denominator integral quotient. If z=r, the equality is quadratic in y. We filter possible z by necessary congruences as described below; no near value in any of these cases survives them.

Above the near interval, r≥t+Z+1 implies r−T_b>Z. If y=r then L<8U⁴/Z. For y=s, L<8U⁵/Z². Since L=C+kM, these bounds give the following inclusive integer counts. In the last column every arithmetic survivor count is zero.

| Old x exponent b | Actual E | Squared prime | Near interval size Z | Far integers k | Near / far survivors |
|---:|---:|---|---:|---:|---:|
| 1 | 630 | smaller | 10,000 | 32,800 | 0 / 0 |
| 1 | 942 | smaller | 10,000 | 32,800 | 0 / 0 |
| 1 | 630 | larger | 1,000,000,000 | 32,829,237 | 0 / 0 |
| 1 | 942 | larger | 1,000,000,000 | 32,829,237 | 0 / 0 |
| 2 | 630 | larger | 100,000 | 779 | 0 / 0 |

For each sieve prime ℓ≤321 both unknown primes are units modulo ℓ. In the near singleton interval we try every nonzero y modulo ℓ, solving the following linear equation for the residue of z:

    [2H_b y² − A(y²+y+1)]z = A(y²+y+1)−E.

In the far interval put J₀=(2H_b C+E)/A, J₁=2H_b M/A. Then σ(L)=J₀+kJ₁. Eliminating z by L=y²z gives the linear equation in k for each nonzero residue y:

    (y²+y+1)(C+kM+y²)=(J₀+kJ₁)y².

If coefficient and constant both vanish, every residue is retained at this step. We remove only residues incompatible with nonzero z, or with nonzero L in the far interval. No modular inverse of M is needed here, so the checks also work at ℓ dividing M. The [director's exact replay](check-square-and-singleton.py) combines a few filters by enumerating all residues of their product, then checks all remaining filters for every surviving integer. Its machine integers address offsets of at most one billion; all arithmetic on H_b, L, bounds and coefficients uses arbitrary precision.

Terra Existence developed the sharper initial bound and reviewed the [smaller-square reduction](../../../existence/e942-20261207/terra-sparse-square-singleton.md). Its [independent exhaustive replay](../../../existence/e942-20261207/terra-sparse-square-singleton-independent.md) uses a different division at 20,000, then exact root isolation rather than the modular k filters. The director developed the two-order split and modular fiber checks. This is a statement about one fixed prefix at all heights of x; it is no exclusion of arbitrary odd weird numbers.

Terra Nonexistence II [reconstructed the larger-square certificate independently](../../../first-abundance/actual-excess-ii/large-square-modular-independent.md), using twice the director's near cutoffs, full ordered pairs of residues, and explicit planted unit pairs to test filter completeness. Its six near and far sets were all empty. The separate [power-residue restriction](fixed-core-powers.md) excludes two squared exterior bases at any heights divisible by two. Together, the least possible maximum exterior exponent for a weird two-base extension of H is at least three.
