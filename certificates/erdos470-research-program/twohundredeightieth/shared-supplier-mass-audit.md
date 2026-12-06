# Audit: a shared q+1 supplier

Let N=Aq^b∏p_i^{2a_i}, with odd b, a_i≥1, at least one p_i, and all marked prime blocks fresh and distinct. Suppose p_i+1|M=q+1 for all i. Put U=∏p_i^{2a_i}, m=gcd(M,p_1+1,…), and R=M/m. Since q^b≡−1 mod M and M|σ(q^b)|σ(N), the exact excess gives

    M|2AU−E,       m|2A−E.

Likewise, p_i+1|2A(U/p_i^{2a_i})−E. The common divisor m is even but need not be ≥4: A=7, q=11, p_i=3,5, all marked exponents minimal, gives N=17325, E=4038 and m=gcd(12,4,6)=2.

Use instead L(m)=max(m/2,m−2), valid for all even m≥2. Write p_i+1=mb_i; the b_i are distinct divisors of R. Since mb_i≥4,

    p_i−1=mb_i−2 ≥ b_i L(m),
    q−1=mR−2 ≥ R L(m).

The actual log index of the marked blocks is at most the sum of reciprocals of p_i−1 and q−1. Therefore

    log I(q^bU) ≤ (σ(R)+1)/[R L(m)].

If A is deficient, δ=2A−σ(A)>0, abundance gives the strict consequence

    L(m)δ/(2A) < (σ(R)+1)/R ≪ log(ω(R)+2).

For the last bound, split the prime factors of R at y=(ω(R)+2)²: Mertens bounds the small-prime Euler product by O(log y), and the contribution of the at most ω(R) larger primes is bounded absolutely. The constants are effective once an effective elementary Mertens bound is fixed.

For fixed E and m>E, if 2A−E≠0, the congruence m|2A−E gives A≥(m+E)/2. In the resonant case A=E/2, if A is deficient then δ≥1 is fixed and the preceding estimate forces ω(R)≥exp(c_E m) after adjusting constants. Consequently R is at least doubly exponential in a positive multiple of m, excluding in particular R≤exp(exp(o(m))) or polynomial M in this branch. The case E=2,A=1 is included; it is not by itself a nonexistence proof.

If the resonant A=E/2 were perfect, the exact excess identity would give σ(V)−V=1 for V=q^bU, which forces V prime, impossible with the marked blocks. This perfect-prefix conclusion is specific to resonance: for a general perfect A, σ(V)−V=E/(2A) need not equal 1. If A is abundant, E≥(σ(A)−2A)V, so its positive excess is scaled by the full marked product. The displayed mass inequality also shows that bounded odd output-prime rank bounds ω(R) up to the possible prime 2, but it does not alone bound the exponents in R or the number of marked blocks.

## Exact E=2, A=1, singleton supplier

Suppose E=2, A=1, b=1, and U=H is a nontrivial square. Since p_i<q, the distinct indices b_i=(p_i+1)/m are all proper divisors of R; the supplier's index R is already included in the full divisor sums. For m>2,

    1/(mb−2) ≤ 1/(mb)+2/[m(m−2)b²].

If ω(R)≤2, then σ(R)/R≤3 and ∑_{b|R}b⁻²≤3/2. Thus m≥6 would give log I(N)≤5/8<log 2. It remains to consider m=2,4. The exact equation becomes

    M(2H−σ(H))=2(H−1).

The deficiency is odd, and H≡1 mod 8, so 16|M. Consequently R is even and, when ω(R)≤2, M is a power of 2 or 2^uℓ^v for a single odd prime ℓ.

The saturated product of all binary Mersenne-prime factors is below P=8128/4455. For instance, use the exact factors at lengths 2,3,5,7 and bound all odd lengths ≥11 by 768/767; the resulting product is already <P. For further possible input primes 2^aℓ^c−1 with c≥1, use ∏(1+x_i)≤1/(1−∑x_i), with x_i=1/(2^aℓ^c−2), after discarding composite candidates.

If ℓ≡2 mod 3, primality forces a+c odd, and the geometric sum of 1/(2^aℓ^c) is (ℓ+2)/[3(ℓ²−1)]. For ℓ=5, remove 1/50 because 49 is composite, and use 1/(u−2)≤(10/9)/u for u≥20; this gives ∑x_i≤139/1620. For ℓ≥11, the corresponding bound is (22/21)(13/360). If ℓ≡1 mod 3, a is odd, giving ∑x_i≤2ℓ/[3(ℓ−1)²]≤26/432 for ℓ≥13. For ℓ=7,m=4, divisibility by m further forces odd a≥3, giving ∑x_i≤7/243. Each of these four bounds has P/(1−∑x_i)<2.

Thus only ℓ=3 with m=2 or 4, and ℓ=7 with m=2, remain when ω(R)≤2. In particular ω(R)≤1 is impossible in this special E=2 singleton-supplier lane. This is not a closure of the remaining two-prime cases or of arbitrary E=2 numbers.

The exact E=2 equation also gives gcd(N,σ(N))=1, so the odd ℓ|M|σ(N) cannot itself be an input. This removes the two cases just left: for ℓ=7,m=2, remove the 7/6 Mersenne factor from P and use ∑x_i≤14/108; for ℓ=3,m=4, remove the 3/2 factor and use

    ∑x_i≤(6/5)∑_{a≥2,c≥1}2^(−a)3^(−c)=3/10.

Both upper products are <2. Thus only ℓ=3,m=2 remains. An independent exact rational grid replay of the 74 pairs (a,c) with 2^a3^c≤100000 finds 26 prime values 2^a3^c−1. Using their actual prime factors in the saturation bound and the geometric tail

    S_tail=(100000/99998)[1/2−∑_{2^a3^c≤100000}1/(2^a3^c)]

gives total cap <2.013173. Deleting any of the grid primes 5,11,17,23,47,53,71,107 makes the exact cap <2. Deleting any of the binary primes 7,31,127 also makes it <2, since their explicit saturation factors occur in P. All eleven bases are therefore forced. The largest is 127; q cannot equal 127 because q+1=M has an odd factor 3, so q>127 and every forced base is a receiver. In particular 128=127+1 and 54=53+1 divide M, hence 2^7·3^3|M. The grid bound is a necessary-condition computation, not a candidate or a complete exclusion.
