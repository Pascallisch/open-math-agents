# Bounds after removing any two prime powers

Let N be an odd abundant integer such that N/p and N/q are deficient, where p and q are any two distinct prime divisors, p<q. Write N=Cpᵃqᵇ with p,q coprime to C. Write the abundancy of C in lowest terms as σ(C)/C=A/X and put D=2X−A. Then

    q < 4X²,                 pᵃ qᵇ < (64X)⁸.

The hypotheses hold for any two primes of a least odd weird number. This bounds its two removed factors at every rank and excess. In particular, writing G=gcd(C,σ(C)), their product is less than (64N/G)^(8/9). All assertions also hold with a rational starting abundancy A/X in [1,2), provided p,q are odd primes not dividing X and the corresponding two immediate deletions have abundancy below two.

## The bound on the prime

Put P=pᵃ, Q=qᵇ, and write Sᵢ(r)=1+r+⋯+rⁱ. The full abundancy is strictly below its infinite-exponent limit. It follows that p<4X/D and

    J=A p q−2X(p−1)(q−1) = 2X(p−1)−λq > 0,      λ=Dp−2X.

The first inequality follows from D/(2X)<1/p+1/q<2/p. The equality λ=0 would force the fresh odd prime p to divide X. If λ is positive, then

    q < 2X(p−1)/λ = (2X/D)(1+A/λ) ≤ 4X².

If λ is negative, the deficient prefix Cpᵃ gives 2XP−A Sₐ(p)=(λP+A)/(p−1)>0, so P<A/(−λ). Crossing two by adding the q power requires q<2XP/(2XP−A Sₐ(p))≤2XP. This again gives q<4X². The proof covers C=1 whenever the crossing hypotheses can hold; two odd prime powers alone have limiting index at most 15/8.

## The bound on both full powers

Let T=64X. The immediate deletions yield two strict inequalities by clearing the geometric sums:

    J < A(p/Q+pq/P),       J < A(pq/Q+q/P).

Indeed the sign of the excess at exponents i,j is the sign of
J pⁱqʲ−A(pⁱ⁺¹+qʲ⁺¹−1). We also have P<2XpQ and Q<2XqP. For example, let d=2XQ−A Sᵦ(q)>0 and m=2XQ−dp. Crossing by p gives m>0. Deficiency one p-step earlier means p^(a−1)m<A Sᵦ(q)<2XQ, which proves the first inequality. The other is symmetric. All margins here are positive integers.

Suppose PQ≥T⁸. We have p<T, q<T² and 2A<T. If Q<2Ap, then PQ<2XpQ²<T³p³<T⁸. If both Q≥2Ap and P≥2Aq, the two inequalities for J≥1 give P,Q<2Apq, again implying PQ<T⁸. We must therefore have

    P<2Aq<Tq,     Q<TqP,     PQ<T³q³,     q>T^(5/3).

The case λ<0 would give P<A<T, too small. For positive λ the prime bound gives q<Tp/λ. If a≥4 then p⁴≤P<Tq<T²p, hence q<T^(5/3). If a≤2 then PQ<TqP²≤Tqp⁴<T⁷. Similarly b≥4 would give q⁴≤Q<TqP<T²q², while b≤2 would give PQ<Tq³<T⁷. Thus a=b=3.

Now pq≥T^(8/3), q<Tp, p>T^(5/6), 0<λ<T^(1/3), and D=(2X+λ)/p<T^(1/6). The expression for the deficient q deletion gives J<A(p/q²+q/p³)<2T^(1/2). Actual abundance and the same deficient deletion give

    0<U=Jp³−Aq<A p⁴/q².

Set F=D²p³−Aλq. Since λq=(Dp−λ)(p−1)−J and A=Dp−λ−D, expansion gives

    F−D(D+λ)p² = A[(Dp−λ)+J+λp] > 0,
    F ≤ 2D(D+λ)p²+DpJ.

The upper bound follows by expanding F, with the discarded term λ(D+λ)−p(D²+3Dλ+λ²)−(D+λ)J negative. We have q²>p³, so λU<λDp²<F. The size bounds also give F/p³<2T^(−1/2)+2T^(−1/3)+2T^(−1)<1 for T≥64. But

    F−λU=(D²−λJ)p³.

This integer multiple lies strictly between 0 and p³, a contradiction. This completes the proof.

A rational crossing illustrates the scale. Take p=1000121, q=1667067357413, X=2500301, A=5p−8. Both primes are certified by trial division in the director’s replay, and the relative abundancy crosses two for exponents (4,2) with both immediate deletions deficient. The related family has p⁴q² of order X⁸ on integer parameters. Infinitely many prime pairs and a realization of A/X as the abundancy of an odd cofactor are both open conditions here. [Source calculations and scope](two-block-denominator-eighth.md).

The director found the quadratic prime bound and a preliminary ninth-power bound on the product. The literature scout found the cubic cancellation that yields exponent eight. The director independently checked the critical inequalities and the exact identity. Cohen’s Theorem 3 gives a related bound on the largest prime-power factor of a primitive rational-abundancy crossing in terms of the rest of that crossing. [Cohen, 1983, pp. 128–129](https://doi.org/10.1017/S1446788700019819)

[Rational and integer controls](check_deletions.py) · [Output](deletions.txt) · [Additive test at one deletion](single-row-deficiency-transfer.md)
