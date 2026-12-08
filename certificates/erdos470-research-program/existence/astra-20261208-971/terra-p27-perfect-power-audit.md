# Independent power obstruction for Posca's physical d=6 prefix

Team Existence, GPT-6.1 Terra Medium, 8 December 2026. This independently reconstructs the physical V and σ(V) from the factor list in [`p27-one-prime-check.py`](../../synthesis/p27-one-prime-check.py). It tests the requested σ(V) congruence only; no Posca mixed-construction search or desk action was performed. The director's earlier [fixed-core power analysis](../../actual-excess-directive/angular/order/fixed-core-powers.md) uses the same classical finite-field characters for *actual excess* 630 or 942. The target here is different: **the prefix P itself has deficiency 6**. Its residues must be recomputed rather than transferred from those negative-sign targets. No literature-wide priority or external referee verdict is claimed.

Let

    V=3²·5·7·317⁴·967·991·997·1033·1051·1087·1951·68311·173592403,
    x=88494327859513,
    P=Vx^b M,  b≥1,  gcd(Vx,M)=1,
    σ(P)=2P−6.

Then **M is not a perfect second, third, fifth or 31st power**, at arbitrary rank and with no upper bound on the heights of its fresh primes. This includes M=1. Equivalently, if M>1, the gcd of all its prime exponents is coprime to 930. The statement also holds for every integer b, not merely positive b, insofar as x^b is interpreted modulo the character moduli.

Indeed σ(V) divides σ(P), by multiplicativity and gcd(V,xM)=1. Put S=σ(V), and note that gcd(2V,S)=6. The exact equality gives

    (V/3) x^b M ≡ 1  (mod S/6).                          (1)

Thus the factors are automatically units modulo S/6, and with C=(V/3)⁻¹ the necessary condition is x^b M≡C. If M=Y^k, applying the kth-power character modulo each listed prime ℓ|S/6 requires χ(x)^b=χ(C), where χ(a)=a^((ℓ−1)/k) mod ℓ. The following entries are reconstructed from the literal V and S, using no external implementation:

| k | ℓ | χ(x) | χ(C) | permitted b mod k |
|---:|---:|---:|---:|---|
| 2 | 31 | 1 | 30 | none |
| 3 | 8539 | 1 | 5986 | none |
| 5 | 2961121 | 1 | 317 | none |
| 31 | 311 | 169 | 89 | 3 |
| 31 | 2961121 | 1951614 | 247917 | 30 |

The two 31st-power constraints require incompatible values for the **same** b. Thus none of the four exponents is possible. This uses only σ(V)|σ(P) and the exact deficiency; it does not require a bound on b or the number or heights of primes in M. □

[Independent replay](terra-p27-perfect-power-audit.py) · [output](terra-p27-perfect-power-audit.out). The script recomputes V and S by geometric sums, verifies gcd(V,x)=1 and gcd(2V,S)=6, trial-proves all four character moduli prime, verifies each divisor of S/6, and evaluates every b residue in the table. It does not prove that a nonspecified M satisfying these congruences exists, that P is a first-failure prefix, or that any odd weird number exists. The four exclusions require the stated physical V and exact deficiency-six equality; they do not apply merely because an arbitrary number is deficient.
