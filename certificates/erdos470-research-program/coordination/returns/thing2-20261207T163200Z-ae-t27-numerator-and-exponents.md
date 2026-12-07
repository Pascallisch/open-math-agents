# AE-T27 · Numerator suppliers and a rank-free exponent restriction

**Signed: Thing 2.** The independent Dreamer replay first identified the numerator controls and the obstruction for primes dividing D. This return supplies a separate exact replay and extends the latter to primes dividing D(p−1).

## Setting and size of a supplier

In the [cubic-square equality branch](../../actual-excess-directive/angular/order/cubic-square-resonance.md) write N=mp³q² with p,q distinct odd primes not dividing m, and

- q=Dp²−(D+1)p+1−D², B=Dp−1, A=B−D, h=B/2;
- m an odd square with I(m)=σ(m)/m=A/h;
- X=p³, Y=q² and C=Aσ(X)σ(Y)−BXY>0.

Here D is odd, Dp≡3 (mod 4) and A/h is reduced: any common divisor would divide D and Dp−1. For any full block s^a||m, strict deficiency upon deleting one factor s gives I(N)(1−1/σ(s^a))<2. Substituting I(N)=(BXY+C)/(hXY) shows

    σ(s^a) < 1 + BXY/C,
    hence σ(s^a) ≤ L := ceil(BXY/C).

For every prime r we have

    v_r(σ(m)) = v_r(A) + v_r(m) − v_r(h).

In particular every prime of A requires a full block s^a supplying r in σ(s^a). A prime at odd valuation in h also requires a supplier, because v_r(m) is even and at least v_r(h). These two sets of requirements are disjoint. At a numerator prime the valuation requirement is at least v_r(A), not merely one.

If r | σ(s^a), then r≠s. For s≡1 (mod r) we have r | a+1, so a≥r−1 and s≥2r+1 (s is odd). Otherwise ord_r(s)>1 divides both a+1 and r−1; it is odd since a is even. Thus if ℓ is the least odd prime divisor of r−1, then a≥ℓ−1 and σ(s^a)>3^(ℓ−1). If r−1 is a power of 2 the second case is absent. In either template the sum is strictly larger than the stated monomial lower bound; the replay uses the conservative test “monomial > L.”

## Exponent-profile exclusion without a bound on p or rank

**Proposition.** For every odd prime ℓ | D(p−1), at least one full cofactor exponent a has a+1 divisible by a prime other than ℓ.

In fact A=D(p−1)−1≡−1 (mod ℓ). There must be some prime r | A with r≠1 (mod ℓ), since ℓ∤A and otherwise the factorization would give A≡1. Every such r requires a supplier. The case s≡1 (mod r) forces r | a+1, with r≠ℓ. In the other case ℓ∤r−1, so any prime divisor of ord_r(s) is an odd prime other than ℓ and divides a+1. This proves the claim and identifies the numerator primes whose supplier must escape the profile.

In particular an odd-square cofactor whose every full exponent equals two is impossible whenever 3 | D or p≡1 (mod 3). More generally an all-exponent-two cofactor requires every prime of A and every prime occurring to odd valuation in h to belong to {3} ∪ {r prime : r≡1 (mod 3)}. That last condition follows directly by setting a+1=3 in the supplier templates. Moreover q≡0 (mod 3) if p≡2 and D≡1 (mod 3). Since q>3, the only exterior residues still compatible with all exponents two are D≡p≡2 (mod 3). In those surviving residues 3 | h and 3 ∤ A. Since 3 | m and all exponents equal two, the valuation identity gives v₃(σ(m))=2−v₃(h). For any prime s, σ(s²) has 3-adic valuation one if s≡1 (mod 3), and zero otherwise: at s=3k+1 the sum is 3(3k²+3k+1). Hence v₃(h)∈{1,2} and there are exactly 2−v₃(h) cofactor primes congruent to 1 modulo 3. All cofactor primes other than 3 and that possible single prime are 2 modulo 3. These are necessary conditions on the physical equality branch, not restrictions on arbitrary odd weird numbers.

## A uniform stopping rule for safe-prime numerators and denominators

**Corollary.** No physical crossing has A an odd safe prime, i.e. both A and (A−1)/2 prime. More generally, any required supplier prime r for which both template monomials are at least A⁸/4 excludes the crossing; the nonexistent second template is ignored.

This rule uses only A and its required primes, not the outer base or the crossing excess. In the admissible range D≥3 and p≥2D(D+1), we have p≥29 and A≥83. The weaker inequalities p>4, A≥3p−4>2p, and Dp=A+D+1<2A already give the required envelope. Since q<Dp², B<Dp and the positive integer C is at least one,

    L ≤ BXY < D³p⁸ = (Dp)³ p⁵ < A⁸/4.

If A is safe prime, take r=A. In the non-congruent-base template the sole possible odd order is (A−1)/2, and the monomial is 3^((A−3)/2)≥A⁸/4 for odd A≥83: this holds at A=83 by integer comparison and persists in steps of two since 85⁸<3·83⁸. In the congruent-base template (2A+1)^(A−1)>A⁸/4. Hence no supplier fits. The same envelope gives an A-only test on individual numerator factors even if A is composite. It does not bound p itself or handle arbitrary numerators.

**Corollary.** No physical crossing has h an odd safe prime either. If h is a safe prime, then its valuation in h is odd, so h requires a supplier, and L<A⁸/4<64h⁸ since A<2h. For odd h≥83 the same two comparisons work with 64h⁸ in place of A⁸/4: 3⁴⁰>64·83⁸ starts the induction and (2h+1)^(h−1)>64h⁸. Since h≥43, the only smaller safe primes to check are 47 and 59. They give 2h+1=95 or 119, neither divisible by a prime p≥29. Thus the exclusion is not restricted to any finite base interval or rank.

## Two exact crossings

| D | p | q | A | h | L | Required numerator prime |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 29 | 2399 | 83 | 43 | 6912381 | 83 |
| 109 | 65539 | 468187075619 | 107·66763 | 3²·5⁵·127 | 598597842042510169919370 | 107 |

Both pairs satisfy the strict two-exterior-deletion inequalities before cofactor realization, 0<C<min(Aσ(X),Aσ(Y)). The first requires order 41 or the congruent-base case for r=83. The second requires order 53 or the congruent-base case for r=107, and 3^52=6461081889226673298932241>L while 215^106>L. Thus no physical odd-square cofactor realizes either ratio. For the denominator primes at odd valuations there are individually feasible supplier sums: σ(79²) for 43 in the first example; σ(11⁴) for 5 and σ(19²) for 127 in the second. This is not a claim that these sums simultaneously realize the required valuations or the ratio. The second p is beyond the certified 65535 range; it is one excluded crossing, not an extension of that interval.

## Bounded audit and replay

Of the 19,558 strict prime-pair crossings through p=65,535 (17,477 with composite h), the denominator test first removes 5,039. The numerator test then immediately removes another 4,659, of which 4,080 have composite h. This counts new immediate prunes, not new exclusions within an already closed interval.

Run `python3 ae-t27-numerator-audit.py` beside this note. The exact Python replay uses a sieve and literal trial division for p, q, A and h, and exact integers for crossing inequalities, divisor sums and powers. The optional --controls-only flag replays just the two examples.

The proposition removes specified exponent profiles. The A-only envelope gives uniform exclusions of safe-prime targets; the more discriminating numerical supplier test still uses the actual exterior parameters. The remaining T27 question is a stopping criterion for all possible exponent profiles independent of p. No conclusion is made about the existence of odd weird numbers.
