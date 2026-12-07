# The two orders of marking remove the exceptional ray for fixed joint support

The Existence lead's [nested gap theorem](joint-smooth-marked-gaps.md) proves a qualitative finiteness statement for the optional-631 construction. The director independently checked the cancellation, the application of the nondegenerate S-unit theorem to a minimal zero sum containing the constant, all fixed-variable branches and both reconstructions of T. This note gives two extensions of the general-slope version.

Assume a,b,c>0, p,q distinct primes, u=p^e and v=q^f with e,f positive, gcd(T,pq)=1, and aσ(uvT)=buvT+c. Use k=k_p and d=d_pq as defined in the linked proof. On its sole possible exceptional ray,

    k(qv−1)=cp(p−1),     b(p−1)vT=k(pu−qv).

The second equality follows by substituting the first into the single-mark identity for vT. Taking q-adic valuations gives f=v_q(c)−v_q(b), since q divides neither pu−qv nor qv−1 nor T. Taking p-adic valuations gives v_p(b)=v_p(k) and then v_p(b)+v_p(qv−1)=1+v_p(c). Thus if q does not divide c/gcd(b,c), there are only finitely many genuine solutions with the prime factors of k and d in a fixed finite set. This uses the actual divisor-sum equation through the reconstruction of T.

There is also an unconditional statement about both orders of marking. Define k_q=q aσ(uT)−b(q−1)uT. For any positive slopes a,b,c and fixed marked primes p,q, only finitely many genuine solutions have k_p,k_q,d_pq all supported on a prescribed finite set of primes. Indeed the Existence theorem leaves only finitely many solutions outside the p-then-q exceptional ray, and applying it after swapping the marked primes gives the same conclusion outside the q-then-p ray. In the intersection, f=v_q(c)−v_q(b) and e=v_p(c)−v_p(b) fix both coordinates. Even k_p is then fixed by k_p(qv−1)=cp(p−1), and the single-mark identity fixes vT. There is at most one genuine solution in that intersection. This deduction is qualitative even though its exceptional intersection is explicit.

All gaps above are positive integers. No growth bound, cofactor-rank bound, or coprime-slope restriction is imposed. This describes the behavior of any infinite sequence of genuine solutions and supplies no effective search limit. It uses an existing finiteness theorem for S-unit equations. The signed Duet return produced the original two-mark gap; the Existence lead derived its link to the director's one-mark gap; the director derived the valuation test and the two-order consequence.
