# Fixed-excess bound for the exceptional (4,2) pair

Independent existence-lead verification of the director's bound, 2026-12-07; no E942 solution, rank-free bound in a moving cofactor, or Dot approval is claimed. The complementary non-(4,2) result and its credit are in literature/two-block-denominator-eighth.md.

Let A<B be positive integers and p<q odd primes with p∤B. Assume the p⁴q² crossing is strict at both immediate deletions and

    A sigma(p⁴) sigma(q²)−B p⁴ q²=C>0.

Set J=Apq−B(p−1)(q−1) and λ=(B−A)p−B. Saturating both powers makes J a positive integer. If λ=0 then p|B, so λ is nonzero.

If λ<0, the q-deletion makes D=Bp⁴−A sigma(p⁴)>0. The exact identity (p−1)D=λp⁴+A, with integral λ<=−1, gives p⁴<A. Also

    D q²=A sigma(p⁴)(q+1)−C < A sigma(p⁴)(q+1).

As D>=1, q<=A sigma(p⁴)<Bp⁴. Thus p⁴q²<B²(p⁴)³<B⁵.

If λ>0, J=B(p−1)−λq>0 gives q<Bp. Since q>p, it also gives λ<B, hence p<2B. Exact geometric expansion gives

    J p⁴q²=A(p⁵+q³−1)+C(p−1)(q−1),
    1<=J<Ap/q²+Aq/p⁴+C/(p³q).

At least one of the three positive terms exceeds 1/3. In the first case q²<3Ap and p⁴q²<96B⁶. In the second p⁴<3Aq<3ABp, so p³<3AB and p⁴q²<B²p⁶<9A²B⁴<9B⁶. In the third p³q<3C, so p⁴q²=(p³q)²/p²<9C². Since B>=2, the negative-λ B⁵ bound is also below 96B⁶. Thus

    p⁴ q² < max(96 B⁶, 9 C²).

The second deletion is among the hypotheses but is not used in this exceptional-pair proof. The separate prior theorem applies to every other ordered exponent profile with threshold parameters A'=2A, X=B, provided gcd(2B,pq)=1, and yields p^e q^f<(8B)^7. This does not establish a uniform bound in terms of C alone when B varies.

For admissible E942, take Q=H p^e q^f, A=104 sigma(H), B=105H, C=157, with p,q fresh and H containing the marked 317 block. The ratio is reduced: gcd(A,B) divides 157 by the full equation, but 157 does not divide 105Q. Freshness gives gcd(2B,pq)=1. Both immediate deletions are strictly deficient directly from the actual excess E(315Q)=942:

    E(315Q/p)=[942−sigma(315Q/p^e)]/p<0,

because sigma(315Q/p^e)>=sigma(315·317)=624·318>942, and similarly at q. This uses no globally least-weird assumption. In this E942 setting B>=105·317, so 96B⁶>9·157² and the exceptional profile has p⁴q²<96B⁶. Together with the prior result, every ordered profile has the coarser bound (8B)^7. Since H and B may move, this is a cofactor-dependent necessary bound, not a solution or global finite search.

The accompanying exact replay has one rational-crossing control with λ<0 and one with λ>0. Both verify actual geometric sums, C, both deletion signs, and the displayed bounds. Their coefficients and small bases are planted arithmetic controls, not E942 inputs. The earlier source's asymptotic rational (4,2) family concerns varying positive excess and so does not contradict this fixed-C improvement.
