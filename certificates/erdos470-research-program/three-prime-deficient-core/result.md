# The proper-divisor sum of a square of two distinct primes never divides its predecessor

In October 2026 Ibrahim Amin Nicola Shnoudi stated the full integer classification in Proposition 10.1 and attributed its formal verification to his project. We give an independent elementary reproof and apply it to a specific minimal divisor-gap failure arising in our study of Erdős 470(i). Our checks here concern the arithmetic proof below. [Shnoudi’s research report, pp. 6–7](https://doi.org/10.5281/zenodo.23674490) · [Project application](rank-three.md)

Let s(n)=σ(n)−n. For any distinct primes p<q and n=(pq)², one has s(n)∤n−1. In particular, no integer 2ʳ(pq)² with p,q distinct odd primes and r≥1 is almost perfect (σ(N)=2N−1). There is no size restriction on p, q or r.

The following elementary classification is stronger. For integers 2≤p<q, there is an integer C satisfying

    (C−1)(p²+p+1)(q²+q+1)=C(pq)²−1                         (1)

if and only if q=p³, in which case C=p. In this more general statement the two quadratic polynomials are formal factors. For distinct primes their product is σ((pq)²) and p³ cannot be prime.

## Proof

Put A=p²+p+1, T=(pq)², and S=A(q²+q+1)−T=(p+1)q²+A(q+1). Equation (1) reads (C−1)S=T−1, so C>1. Multiplication gives

    (p−C)S=(q+1)(p³−q).

If q>p³ then 0<C−p<(q+1)q/S<1. If q=p³ the equation holds with C=p. It remains to exclude C<p.

Write x=p−C, y=q−C, J=C(p+q−1)−pq. Rearranging (1) gives

    J=x/(q+1)+y/(p+1),       xy=C(C−1)−J.

For a direct check, multiplying the first identity by (p+1)(q+1) gives zero residual exactly when (1) holds. Thus J is a positive integer, q+1 divides x(p+1), and xy<p². Consequently

    (q−p)(q+1) < p²(p+1),           q/p < √p+1.

Indeed q−p<y and q+1≤x(p+1). If q≥p(√p+1), then (q−p)q≥p²(p+√p)>p²(p+1).

Set H=J+2≥3, V=p+q+2, P=(p+1)(q+1) and D=C+1. Then HP=V(V−D) and H=D(V−3)−P+4. Eliminating P gives

    L=(H+1)V−3H,              DL=V²+H(H−4).
    K=(H+1)²D−(H+1)V−3H,      KL=H(H−2)(H²+2).                 (2)

Since V>3, L is positive and so is the integer K. Further K≡3 modulo H+1, which implies K≥3. But H<q/p+3<√p+4 because x/(q+1)<1 and y/(p+1)<q/p. Thus V>p(H−2). For p≥36, p(H−2)>3H, whence L>pH(H−2). Equation (2) now gives

    3 ≤ K < (H²+2)/p < ((√p+4)²+2)/p < 3.

The last inequality holds already at p=36 and the right-hand side decreases thereafter.

For 2≤p≤35, test the exact 2,744 integer pairs p<q with (q−p)(q+1)<p²(p+1). None gives an integer C<p. A second check avoids the q bound entirely. At each of the 595 pairs 2≤p≤35 and 1≤C<p, solve aq²−bq−(b+1)=0 with a=p²−(C−1)(p+1) and b=(C−1)(p²+p+1). The only positive integral roots occur at (p,C,q)=(8,2,2),(27,3,3), both with q<p. The short standard-library verifier includes the two independent loops. [Code](rigidity.py) · [Exact output](rigidity.txt)

## Consequences and precedent

For n=(pq)² with distinct primes, s(n)|(n−1) would give C=1+(n−1)/s(n), contradicting (1). For odd p,q, almost perfection of 2ʳn would give (2ʳ⁺¹−1)σ(n)=2ʳ⁺¹n−1 by multiplicativity, another instance of (1).

Te Riele calls the numbers satisfying k·s(n)=n−1 the associated sets M*ₖ, equation (3). Antalan and Dris, Lemma 2.4 and Remark 2.1, ask whether any odd square with at least two distinct prime factors belongs to A059046. Shnoudi’s Proposition 10.1 already handles squares of a product of two distinct primes. His Theorems 6.1–6.4 also address almost-perfect numbers with two odd prime bases and other exponent patterns. Their question includes arbitrary larger exponents and other numbers of prime factors. The usual definition of k-hyperperfect uses k(s(n)−1)=n−1. [Te Riele, 1984](https://www.fq.math.ca/Scanned/22-1/teriele.pdf#page=1) · [Antalan and Dris](https://arxiv.org/pdf/1602.04248#page=4) · [OEIS A059046](https://oeis.org/A059046)

For the Erdős 470(i) project, Team Nonexistence found that a possible failure of a divisor-sum gap inequality in a specific three-prime case would require (1). The director independently rederived Shnoudi’s integer classification by the argument above. Both research leads independently checked the unrestricted argument and the small cases. The literature scout located Shnoudi’s priority and the directly related Antalan–Dris question. The director verified Proposition 10.1 in the archived October report, with PDF SHA-256 61afd43c921867e680b3ca0fbc1461ba6cc5ae70a98ed6766dadb23f68d906df. Dot's adversarial review is pending. [Exact auxiliary theorem and its remaining cases](rank-three.md)
