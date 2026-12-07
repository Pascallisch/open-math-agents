# Complementary divisor counts do not force pure-block overlap

7 December 2026. This is an exact-E limitation of a proposed two-block interval method. The director supplied the squarefree dense-reserve primitive crossing in `nonexistence/primitive-congruences.md` and its shifted-target strengthening; the literal input below was already checked in `bounded-paired-packets.md`. No odd weird integer is claimed.

For coprime full blocks A,B with N=AB, write U(A),U(B) for the subset sums of their distinct divisors. A necessary condition for the pure-block row equation E=x+y, x∈U(A), y∈U(B), is

    E ≤ σ(A)+σ(B).                                             (1)

This overcounts the common physical divisor 1 and hence is a valid necessary condition even when the two subsets must be disjoint. Its violation also defeats every interval-overlap certificate contained in these two pure rows. It does not defeat mixed divisors ab with a|A,b|B.

## Genuine physical control

The prior strictly primitive abundant control has

    N=62295300628704927,  E=944348085822146,
    A=109·79·67·43·7=173658037,       σ(A)=210636800,   τ(A)=32,
    B=103·3⁴·73·31·19=358723971,      σ(B)=595978240,   τ(B)=80.

Thus σ(A)+σ(B)=806615040<E on the same integer. The companion checker verifies exact sigma, all ten positive maximal-deletion deficiencies, the full-block split, and every new inequality (a_p+1)^2≤τ(N)=2560. The previously frozen witness in `two-row-packet-control.py` uses physical proper divisors and shows this input is semiperfect; it is not a weird candidate.

## Unbounded counts on both sides

The shifted dense-reserve construction supplies primitive odd squarefree N, parameter Y→∞, with k→∞ selected primes in [Y,2Y], all prime factors at most 2Y, and

    E ≥ N/(8Y²).                                               (2)

Indeed the director's reserve crossing can target T+δ, δ=1/(16Y²). The weight spacing and original brackets give an overshoot at least δ and less than w(2Y), so all prime deletions are deficient and E/N=2(exp(overshoot)−1)≥2δ. The pool and bracketing are those in the cited construction, not a separate numerical search. The strengthened family can be taken semiperfect by the existing dense-shell fold, but the obstruction below does not need that extra property.

Greedily allocate every prime factor to the smaller of the running products. The resulting coprime full blocks satisfy 1/(2Y)≤A/B≤2Y, hence

    sqrt(N/(2Y)) ≤ A,B ≤ sqrt(2YN).

Every odd N above is squarefree, so σ(A)<2A and σ(B)<2B; N≥Y^k. For large Y, (2) is larger than 4sqrt(2YN), and (1) fails. Since every prime factor is at most 2Y, each block contains at least log(sqrt(N/(2Y)))/log(2Y) prime factors. Both τ(A) and τ(B) therefore tend to infinity, as does their product τ(N). The new marked-prime inequalities hold automatically: every exponent is one and τ(N)≥4.

Consequently no universal upper bound on τ(A)τ(B), or lower-threshold guarantee in both τ(A),τ(B), follows merely from failure of this pure-block overlap, even under strict primitive odd abundance and the new height inequalities. This says nothing adverse about a certificate using mixed physical rows. For singleton blocks, allowing both layers of a prime already gives all N-divisors, so proving such a full-row hit at the true E is precisely the remaining semiperfection problem.
