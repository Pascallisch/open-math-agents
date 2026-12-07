# Strict-primitive heights from a saturation crossing

Terra, 2026-12-07. The director supplied the saturation-crossing idea and the next-base inequality; this note independently checks it and gives an explicit divisor-count consequence. It applies to every strictly primitive odd abundant integer, with no excess-size assumption. It is not a bound in terms of total rank alone and does not by itself give an E subset sum.

Let N=p^a M be strictly primitive odd abundant, with gcd(p,M)=1. Write the complete prime-power blocks of M in increasing base order as r_i^(b_i), and let k=ω(M), n=τ(M). There is at least one such block. Put R_0=1 and R_i=∏_(j≤i)r_j^(b_j). At any prefix set

    L(R)=2(p−1)R−pσ(R).

L(R_0)=p−2>0. The p-saturated index at M exceeds 2 because the actual N is abundant, so some prefix has L<0. Equality cannot occur: L(R)≡−2R mod p and p∤R. Let j be the first negative prefix.

Immediately before a step i≤j let R=R_(i−1), L=L(R)>0, let r=r_i, and let m=k−i+1 count remaining blocks. Their actual product of indices must bridge the current saturation deficit. Since all their bases are at least r,

    (r/(r−1))^m > 1+L/(pσ(R)).

Using log(1+x)≥x/(1+x) and log(1+x)<x gives

    r−1 < m(1+pσ(R)/L).                                      (1)

Every R_i is a proper divisor of N and strictly deficient, so σ(R)<2R. With L≥1, m≤k, p≥3, (1) gives r_i<3kpR_(i−1). Put X=3kp. Induction, using τ(R_i)=(b_i+1)τ(R_(i−1)), now gives

    R_i < X^(τ(R_i)−1) ≤ X^(n−1),   i≤j.                    (2)

At the first negative prefix R_j, deficiency of N/p implies p^(a−1)R_j is deficient. Combining it with L(R_j)<0 gives the exact inequality

    p^(a−1) < σ(R_j)/(−L(R_j)) ≤ σ(R_j)<2R_j.               (3)

Therefore the explicit, size-independent height restriction is

    a−1 < log₃2 + (n−1)(1+log₃(3k)).                         (4)

Since k≤floor(log₂n), this is O(n log log n) with n=τ(M), irrespective of how large the complementary prime bases are. One may use the sharper actual crossing prefix and denominator −L(R_j) in (3). This does not bound a by k alone, since n is allowed to grow with the other heights.

For the genuine strictly primitive N=342225, p=3 has a=4 and M=25·169, k=2,n=9. The first saturated crossing is at r=13 after R=25; before it L=7 and 12<1+3·31/7. Afterward L(4225)=−119 and 3³<5673/119. The same input at p=13 has M=81·25, first crossing at r=5 and 13<3751/163. `primitive-height-crossing-check.py` verifies these actual prefixes, all strict deletions, and the remaining-block inequality, including the initial m factor. The sample is semiperfect and does not stand for a hypothetical odd weird candidate.

The conclusion can bound an explicitly selected exponent when the complementary divisor count is independently controlled, which may shorten a physical-row search. It supplies no uniform short divisor interval, no bound independent of τ(M), and no actual-E representation by itself. Similar saturation and deficient-prefix arguments occur in the earlier sparse-tail and crossing literature; the director's formulation is credited here, and this note makes no literature-priority claim.
