# Bounded denominators in the two-prime-square divisor-sum problem

Let p<q be distinct primes, n=(pq)² and s(n)=σ(n)−n. The reduced denominator of (n−1)/s(n) tends to infinity over such pairs: for each bound there are only finitely many pairs below it, and they can be computed. The smallest denominator is **10**, attained only at (p,q)=(3,11). Here n=1089, s(n)=640 and (n−1)/s(n)=17/10. The next denominator is 11, attained only at (2,3).

It follows that for each fixed positive deficiency d there are only finitely many triples (c,p,q) with c coprime to pq and d(c)=d(c(pq)²)=d, where d(c)=2c−σ(c). For 1≤d≤12 there are none. In particular, two fresh squared primes cannot preserve a deficiency of four or five at any size. Possible auxiliary gap failures can still change the deficiency or involve other exponent patterns. This does not settle Erdős 470(i).

## General rational descent

Take any integers 2≤p<q, put T=(pq)², S=(p+1)q²+(p²+p+1)(q+1), and let C=1+(T−1)/S=a/b in lowest terms. The integer-level classification is Shnoudi’s Proposition 10.1. At b=1 the only pairs have q=p³, which is incompatible with q prime. [Prior result and independent proof](../three-prime-deficient-core/result.md)

Fix b≥2. We have 1<C<p+1/(p+1) by (p−C)S=(q+1)(p³−q) and q(q+1)(p+1)<S. For p<B=max(64,16b+36) there are finitely many possible a. At each such a the exact quadratic is

    [bp²−(a−b)(p+1)]q² = (a−b)(p²+p+1)(q+1)+b.

Its leading coefficient is positive by the strict upper bound on C. For p≥B, the denominator bound gives C<p. Put x=p−C, y=q−C, J=C(p+q−1)−pq, H=J+2, V=p+q+2, P=(p+1)(q+1), D=C+1. As in the integer proof,

    J=x/(q+1)+y/(p+1)>0,                xy=C(C−1)−J<p²,
    HP=V(V−D),                           H=D(V−3)−P+4,
    L=(H+1)V−3H,                         DL=V²+H(H−4),
    K=(H+1)²D−(H+1)V−3H,                 KL=H(H−2)(H²+2).

Now q+1 divides bx(p+1), so (q−p)²<b p²(p+1) and H<4+√(b(p+1)). Also H≥2+1/b, V>p(H−2), and p(H−2)>3H. Thus L>pH(H−2) and 0<K<(H²+2)/p<4b. For the last numerical inequality use p≥64, giving 4/√p≤1/2 and √(1+1/p)<9/8.

Write j=bH and k=b³K, both integers. One has

    k−3b³=(j+b)[(j+b)(bD)−b²(V+3)].

If K≠3, then 2b<j<4b⁴ and 0<k<4b⁴. For each pair satisfying j+b | k−3b³, H=j/b and K=k/b³ determine L,V,D,P in succession. Integer roots of Z²−VZ+P give p+1 and q+1. This finite search leaves no unbounded parameter. It also gives the coarse effective bound p<17b⁹ since K≥1/b³, H<4b³, and p<(H²+2)/K.

### The exceptional value K=3

Here V=H(H²−3H+5)/3 and D=(H²−4H+9)/3. Since V is integral, H satisfies a monic integer cubic and is an integer. Let g=H³−5H²+11H−12. Substitution gives

    9(q−p)² = g² + 4(2H²−6H+9).

For H≥6, this lies strictly between g² and (g+1)². The difference between 2g+1 and the positive added term, written at H=6+w, is 2w³+18w²+46w+1. At H=3,4,5 the candidate squares are 45,324,1965. Only 324 is square, giving (p,q,C)=(2,8,2) and b=1. This removes the exception for every b≥2.

### Exact small denominators

Two programs independently computed every pair at each b between 2 and 11 inclusive. The first uses small-p quadratics in q and the rational (j,k) enumeration. The second uses the divisors of b(p+1)²(p²+1)(p⁴+1) for small p. To prove completeness there, let S(Y)=(p+1)Y²+(p²+p+1)(Y+1). The equation implies S(q)|b(q+1)(q−p³). Modulo S(q) each S(v) is a multiple of v−q, so S(q) divides bS(−1)S(p³), giving the stated integer. At large p the second program loops over k, factors |k−3b³|, and checks the reconstructed discriminant using integer arithmetic. Results agree: no pairs for b=2,…,9, one pair each for b=10 and 11. These exhaust arbitrary ordered integer bases 2≤p<q at each of these nonintegral levels.

    python -BI rational.py 2 3 4 5 6 7 8 9 10 11
    python -BI crosscheck.py 2 3 4 5 6 7 8 9 10 11

The second command requires SymPy. Numerators in the receipts correspond to C, which is one plus the divisor-sum quotient in the theorem. [First computation](rational.py) · [First receipt](rational.txt) · [Independent integer computation](crosscheck.py) · [Independent receipt](crosscheck.txt)

### The deficiency consequence

For gcd(c,pq)=1, multiplicativity gives d(c(pq)²)=d(c)=d>0 exactly when C=2c/d. Its reduced denominator divides d/gcd(2,d). Each allowed (p,q) gives at most one c. At d≤12 this denominator is at most 9 except for the possibility b=11, d=11. The unique b=11 pair has C=18/11, forcing c=9, whereas d(9)=5. This also excludes it. For larger d, the finite algorithm tests both the deficiency and coprimality of each resulting c.

The director derived the rational-level reduction and the two enumerations. Team Nonexistence independently checked the denominator arithmetic and derived the same consecutive-square argument for K=3. Both teams verified the preceding integer proof. The literature scout located Shnoudi’s earlier integer classification. The rational theorem here concerns a fixed reduced denominator and a varying numerator. Dot’s adversarial review is pending.
