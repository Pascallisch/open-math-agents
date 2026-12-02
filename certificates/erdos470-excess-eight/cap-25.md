# Odd weird numbers of excess eight have at least 27 prime factors with multiplicity

Write Ω(n) for the number of prime factors with multiplicity. The exclusion covers all positive odd n with σ(n)=2n+8, 7∤n and 15∤n. These last two conditions are equivalent to weirdness at this excess. Complementing inside the proper divisors exchanges sums n and 8, and the only distinct odd partitions of 8 are 1+7 and 3+5. No bound is placed on n or on any prime divisor.

The five-distinct-prime proof in `README.md` treats widths through five. The exact Euler valuation forces one exponent 1 mod 4 and all other exponents even; hence Ω is odd. At Ω≤25 the only additional widths are 6 through 13. The native replay chooses the next prime and its exponent together, exhausts the multiplicity budget and iterates ordered primes until the rational abundancy upper bound falls below 2. At a deficient prefix m with S=σ(m), D=2m−S and L primes left, Bernoulli gives p<2mL/D for the next prime p. If L≥2 then p>S/D; a nondeficient mp would exceed the target excess on the next extension. The initial common-prime and special-exponent filters are justified in `README.md` and `README.md`.

## The last two primes

Let p be the penultimate prime with exponent a and define X=mpᵃ, T=Sσ(pᵃ), d=2X−T>0, V=2X/d. At the final prime q>p with exponent b, the equation is Tσ(qᵇ)=2Xqᵇ+8. If b=1 it gives V−(q+1)=8/d. If b≥2, multiplication by q−1 gives

    V−q = (T/d+8(q−1)/d)/qᵇ.

Here T>8, and Xq must remain deficient when b≥2: otherwise increasing the q exponent raises the excess above 8. Thus T/d<q. Whenever d>8p, in both cases V lies between an integer and that integer plus 2/p. This lets the verifier discard a wide penultimate-prime range cheaply while retaining the usual exact GMP terminal equation for every surviving candidate.

All bounds in this step use unsigned 128-bit integers. Set r=S/D and let r₀=floor(2²⁰r)/2²⁰, r₁=r₀+2⁻²⁰. Then

    V = (r+1) / (1−r(1/p+…+1/pᵃ)).

For a=1 use the endpoint bounds (rᵢ+1)p/(p−rᵢ). For a≥2 use

    (r₀+1)p²/(p²−r₀(p+1)) ≤ V ≤ (r₁+1)(p−1)/(p−1−r₁).

The lower endpoint uses the first two reciprocal powers, the upper the whole infinite series. The test is used only for 65,536≤p<2³⁴, with the enclosing prime range below 2³⁴. In numerator and denominator form these expressions have at most 124 bits after clearing 2²⁰. A nonpositive prospective denominator always triggers exact fallback. Let H be the upper endpoint. Only when floor(H)<min(floor((m−1)/4),2⁶²) do we invoke the sieve: H<m/4 implies d=2mpᵃ/V>8p. If both endpoints have the same integer part and the lower endpoint's fractional part exceeds 1/32,768, every enclosed V is too far above that integer, since 2/p≤1/32,768. All comparisons use integer quotient and remainder with strict tests, so endpoints are retained. The remainder multiplication for the final comparison is bounded by 2¹⁰⁴.

`pair_e8.cpp` also optionally subdivides previously computed odd divisor-sum factors by trial factors through 1,001. A Jacobi symbol of −P equal to −1 or 0 on any such divisor excludes the assigned special prime P. This is the same necessity as the block filter in `README.md`. No complete factorization is required.

## Replay

Use a 64-bit GNU MP installation and leave assertions enabled. Width 10 uses `pair_e8.cpp`. The other seven widths use `residue_e8.cpp`. No external data is needed.

```sh
c++ -O3 -std=c++17 residue_e8.cpp -lgmpxx -lgmp -o /tmp/e8-residue
c++ -O3 -std=c++17 pair_e8.cpp -lgmpxx -lgmp -o /tmp/e8-pair
for width in 6 7 8 9 11 12 13; do /tmp/e8-residue 25 "$width" || exit 1; done
/tmp/e8-pair 25 10
python3 -IB check_eight.py
c++ -O3 -std=c++17 pair_controls.cpp -lgmpxx -lgmp -o /tmp/e8-controls
/tmp/e8-controls
```

| Width | Terminal prefixes | Exact terminal exponent tests after filtering |
|---:|---:|---:|
| 6 | 221 | 8 |
| 7 | 1,851 | 8 |
| 8 | 21,502 | 16 |
| 9 | 1,043,664 | 54 |
| 10 | 25,247,565 | 448 |
| 11 | 7,073,454 | 38 |
| 12 | 39,967 | 11 |
| 13 | 460,346 | 9 |

All widths completed and no terminal equation had a solution. The widest numerical upper bound on the penultimate prime in the width-ten replay was 7,508,746,904. `pair_controls.cpp` constructed 1,413 exactly positive two-tail equations before the unrelated requirement that S be a divisor sum. It also compared 139,964 exact GMP ratios against the fixed-point sieve's decisions, including 92,956 certified rejections. Direct divisor sums recover 56, 368 and 836 at E=8, with 836 weird and the other two semiperfect. Together these results give Ω(n)≥27 on this excess-eight branch. Codex prepared the native multiplicity replay and the interval sieve, independently of the project lead's Python search.
