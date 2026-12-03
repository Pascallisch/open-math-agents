# The first nonprimitive excess for four classes of odd numbers

Let E(n)=σ(n)−2n. Call an abundant integer primitive if every proper divisor is deficient. The table gives the least positive excess of any odd number in the indicated class with a nondeficient proper divisor. The minimizer in each row is unique.

| Odd numbers covered | Least nonprimitive excess | Integer attaining it |
|---|---:|---:|
| All | 138 | 2,835 |
| Coprime to 5 | 2,730 | 243,243 |
| Squares | 921 | 11,025 |
| Squares coprime to 5 | **1,241,331** | **1,524,043,521** |

Every minimizer is semiperfect. Consequently **every odd weird number coprime to 5 at positive odd excess at most 1,241,331 must have all proper divisors deficient**. An odd number with odd excess is a square. At arbitrary positive excess the corresponding threshold for odd weird numbers coprime to 5 is 2,730. These results impose no limit on the integer or its number of prime factors. The possibility of a primitive odd weird number remains open.

The first row lies within the scope of Cohen's tables of nonprimitive solutions at shifts up to 210. Robbins treated nonprimitive solutions of σ(n)=2n+t through t=100 and used a maximal nondeficient proper divisor of the form n/p. Our computation uses this reduction with additional square and prime-divisor conditions. [Cohen, *Generalised quasiperfect numbers*](https://doi.org/10.1017/S000497270001159X) · [Robbins, *A class of solutions of the equation σ(n)=2n+t*](https://www.fq.math.ca/Scanned/18-2/robbins.pdf)

## Why the enumeration is finite

If an odd N has a nondeficient proper divisor, it has one of the form N/p for a prime p. Every proper divisor divides at least one such N/p, and the index σ(n)/n increases under divisibility. Write N=g p^(a+1), gcd(g,p)=1, and put s=σ(g), δ=2g−s. The two identities used in the checks are

    E(gp^(a+1)) = p E(gp^a) + s
    (p−1) E(gp^a) = (2g−pδ) p^a − s.

Given an upper bound H on E(N), the nondeficient predecessor implies s≤H and hence g≤H. A square N requires g to be a square and a to be odd. The two coprime-to-5 rows exclude 5 from g and p.

For deficient g, the second identity forces pδ<2g. For abundant g, E(gpᵃ)≥E(g)>0, so p≤(H−s)/E(g). Both verifiers explicitly compute s for every possible odd g in their range, including g=1, and verify that no g is perfect. These steps bound p without any assumed cutoff on N.

The first verifier computes σ(g) by factorization, finds the first allowed exponent a for which gpᵃ is nondeficient and records the next excess. Further allowed powers give larger excess by the recurrence. A known example supplies H in each row. In the last row the initial example has H=5,541,921.

The independent verifier starts at the claimed minimum in each row and computes σ(g) by summing divisors. Writing K=2g−pδ, all admissible P=pᵃ must satisfy

    ceil(s/K) ≤ P ≤ floor(((p−1)H+s)/(pK)).

It enumerates every prime power in this closed interval, reconstructs N and N/p and checks their actual divisor sums. It also provides a subset of proper divisors summing to E(N) for each minimizer. The complement of such a subset sums to N. For example, the five proper divisors 1,184,183, 53,361, 3,549, 231 and 7 sum to 1,241,331 in the fourth row. This distinguishes the threshold example from a witness.

## The team's squarefree gcd-three family

For any squarefree abundant N, write P for its largest prime. It is primitive abundant exactly when E<2N/P. In fact for every p dividing N the deficiency after deleting p is

    2N/p − σ(N/p) = (2N/p−E)/(p+1).

Positivity for P implies positivity for every other p. In the team's family N=m∏p, with m=443,381,204,805 and every appended prime larger than the largest prime of m, any nonempty tail gives N/P≥m. Thus **all proper divisors** are deficient whenever 0<E≤442,612,115,643, the range of the five-excess criterion. This applies to every ordering of the primes. [Five-excess proof](../../../erdos470-gcd-three/five-excess/README.md)

A separate calculation below gives 584 rigorous upper bounds on ordered primes in the excess-665286 product equation and an explicit residue modulo a 1,195-bit integer. [Ordered prime restrictions and product congruence](duet/README.md)

    python -BI search.py
    python -BI audit.py

Codex established these project results for Pascal Wallisch. [Reproducible output and semiperfect certificates](results.txt)
