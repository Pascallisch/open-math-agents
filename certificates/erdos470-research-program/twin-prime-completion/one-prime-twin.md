# The only genuine twin target with one unrestricted prime

Team Existence, 4 December 2026. Fix the corrected seed B=3⁶·13·1471⁴·8125931461². Multiply it by any subset of the 77 specified old primes, with an independent exponent 12 modulo 13 on each chosen base, to form W. Let A=Wqᵉ for any fresh prime q>2000 and integer e≥1. Put d=σ(A)−2A. Then

* A is odd weird exactly when d is 6 or 18.
* If u=(A−15)/6 and v=u+2 are prime, Auv is odd weird exactly when d=−24. In this case its excess is 18.

These equivalences are conditional on the given factorization. An example attaining any of these shifts on this family has yet to be found. The director independently checked the identities and the terminal divisor rows. [77-prime theorem and wide replay](menu-proof.md) · [Executable finite checks](team-replay/verify_cancellation_E18_terminal.py) · [Signed shift and positive controls](team-replay/cancellation-E18-one-prime-twin.json)

## Resolving the eight small shifts

The 77-prime theorem with one unrestricted fresh prime implies that d<−24 gives a deficient twin product, that every abundant cofactor with d≥36 is semiperfect, and that all intervening arithmetic shifts belong to {±6,±12,±18,±24}. A semiperfect W gives semiperfect multiples immediately. In the remaining small-shift case W is deficient and I(W)>1999/1000. Its six compulsory old primes include 11 and 37. All proper-divisor sums of A contain an interval [36,V] with V>(9/20)σ(A)>0.89A. The first inequality follows from the proven divisor layers after adjoining q, the second from d≥−24 and A≥B.

The full list of divisors through 18 is 1,3,9,11,13. Its subset sums omit 6 and 18. In contrast, 12=3+9 and 24=11+13. This proves the criterion for A itself.

For prime u,v the two exterior divisors are coprime to A and to each other. In fact A=6u+15=6v+3 and u,v>5. Put r=d+24. The excess of the twin product is

    Δ=18+r(u+1)(v+1).

At r=0 the two exterior primes are larger than 18 and the same five small divisors show that Δ=18 cannot be represented. When r>0, use four disjoint sets of proper divisors of Auv. They are the proper divisors of A scaled in turn by uv,u,v,1. Choose a small representable t, write δ=r−t, and use the identity

    Δ=t·uv+(δv+r+δ)·u+t·v+(r+18+2δ).

| d | r | t | Coefficient at u | Coefficient at 1 |
|---:|---:|---:|---:|---:|
| −18 | 6 | 4 | 2v+8 | 28 |
| −12 | 12 | 12 | 12 | 30 |
| −6 | 18 | 17 | v+19 | 38 |
| 6 | 30 | 30 | 30 | 48 |
| 12 | 36 | 36 | 36 | 54 |
| 18 | 42 | 42 | 42 | 60 |
| 24 | 48 | 48 | 48 | 66 |

The small values use 4=1+3, 12=3+9, 17=1+3+13, 28=1+27 and 30=3+27. All other constants through 66 lie in the required interval whenever they occur in the table. Since v=(A−3)/6 and A≥B, the two growing coefficients lie in [36,0.89A]. The four chosen representations therefore give Δ as a sum of proper divisors without repetition. Complementing in the set of all proper divisors proves semiperfectness.

## Terminal arithmetic at the remaining target

For a fixed W of deficiency D=2W−σ(W)≥96, any small signed shift satisfies

    (2W−Dq)(1+q+⋯+qᵉ⁻¹)=D+d.

Consequently q is the largest odd integer strictly below 2W/D. For this one q successive geometric sums grow by a factor greater than q, while (D+24)/(D−24)≤5/3. There is at most one possible exponent across every shift with |d|≤24. The executable control uses the actual odd W=3²·5·11·31·41=629145. Its σ(W)=1257984 and D=306. It recovers q=4111 and e=1, with the actual signed final excess 18. This separate cofactor represents 18 as 1+3+5+9.

For d=−24 there is a further restriction from the parity of the divisor sum. Since 2A−24 has exactly one factor of 2 and σ(B) already has that factor, every extra selected exponent is even. The old exponents are 12 modulo 26 and the fresh e is even. In particular

    0<2W/D−q=(1−24/D)/(1+q+⋯+qᵉ⁻¹)<1/(q+1).

Every such q also divides σ(W)+24 by reducing the final divisor sum modulo q. The class 13|e is excluded by the 77-prime character proof.

## Finite prefix subfamilies at arbitrary exponents

Order the 77 old inputs increasingly. A support qualifies if at most four smaller listed primes are missing before its largest chosen prime. The empty set qualifies as well. This gives 21187244 distinct supports. On each, every allowed old exponent and every fresh prime q>2000 of arbitrary positive exponent is covered.

The replay encloses the abundancy of each old cofactor between the exact twelfth-power and saturated products. All intermediate integer roundings at a scale of 10⁴⁰ are outwards. It finds 7617642 supports whose upper abundancy is below 1.999 and 13414724 whose lower bound already reaches two. The other 154878 supports have a positive lower bound for the deficiency. On each of these, let [l,h] contain 2W/D for every choice of old exponents. With Dmin a rigorous lower bound for D, the e=1 case requires the interval to meet [q+1−24/Dmin,q+1+24/Dmin]. Any e≥2 requires it to meet (q,q+(1+24/Dmin)/(q+1)]. In total 53632 occurrences of odd bases pass this interval test.

Let P be the product of the selected old primes. At each active output prime ℓ used in the original certificate let h=(ℓ−1)/13. Outside a common factor with q a true candidate must satisfy

    (qʰ)ᵉ=(dP/(2B))ʰ mod ℓ.

Indeed every old exponent is −1 modulo 13 and h is even. A shared q=ℓ would force ℓ|d, which is impossible for q>2000. Taking one and the same exponent class across all the outputs eliminates all 53632 candidate occurrences at all eight small shifts. The verifier plants four nonempty character projections and exercises the exact geometric identity on forty signed higher-exponent controls. This proves the two exclusions in this prefix subfamily, without any bound on the exponents or the possible exterior prime. [Prefix solver](team-replay/cancellation_E18_terminal_prefix.py) · [All supports and outcomes](team-replay/cancellation-E18-terminal-prefix-four.json)

The director separately enumerated supports in increasing order of their next selected prime. A different scale (10³⁷) and separate intervals for exponent one and higher exponents returned the same 21,187,244 supports, all three category totals, all 53,632 possible base occurrences and zero surviving assignments. [Independent program](prefix_check.py) · [Exact counts](prefix-result.json)
