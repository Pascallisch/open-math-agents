# Rigid square branch: shared factors and a scaled packet

Terra; 2026-12-07. This develops the director's rigid a=2 branch and records a failed easy repair. Assume p is an odd prime, 0<t<p, h=t(2p+1) is deficient, d=2h−σ(h)=4t, E=2t(p−1), and t≡3 mod 4. Write m=2p+1. The two physical rows of N=p²h are available. In particular

    σ(h)=2t(m−2),     gcd(h,σ(h))=t.                           (1)

The gcd identity uses gcd(m,2(m−2))=1. The 2-adic valuation of σ(h) is exactly 1, so h has exactly one prime to an odd exponent; that prime is 1 mod 4. For any q≡3 mod 4 with odd e=v_q(m), f=v_q(t) is positive and odd, and

    v_q σ(h/q^(e+f))=f,    σ(q^(e+f)) | t(m−2).              (2)

The first identity uses σ(q^(e+f))≡1 mod q. Thus a distinct prime-power block must supply q to σ(h), at exactly the height f. At least one such q exists since m≡3 mod 4. In particular gcd(t,m)>1; m cannot be prime because t<p<m. If additionally t=q^f, then σ(q^(e+f)) divides m−2, because it is odd and coprime to q. It follows that m−2≥σ(q^(e+f))>q^(e+f); writing m=q^e u gives u>q^f=t. These are necessary conditions, not a contradiction.

There is a stronger squarefree-kernel formulation. Let u=sf(t), v=sf(m), and g=gcd(u,v). Since sf(h) is a single prime ℓ≡1 mod 4, (u/g)(v/g)=ℓ. Thus one of u/g,v/g is 1 and the other ℓ, and g≡3 mod 4. This is a rank-free restriction on the overlap, beyond merely sharing a prime. Here sf means the product of primes of odd valuation.

A restricted physical packet consists of all divisors t k with k a proper divisor of m, plus their p-multiples. These are distinct actual divisors because t k|tm=h, p∤h. At E=t(m−3)=t(2p−2), every p-multiple except pt exceeds E. Consequently this packet represents E exactly iff either m−3 or p−2 is a subset sum of proper divisors of m. This is an exact criterion for the restricted packet, not for all physical divisors of N.

The first alternative might seem automatic when δ(m)=2, where δ(m)=2m−σ(m): use all proper divisors of m except 1. However, that case is impossible for odd prime p. Since m≡3 mod 4, σ(m) is divisible by 4, hence δ(m)≡2 mod 4. Suppose δ(m)=2. Then σ(m)=4p. A q≡3 mod 4 occurring to odd exponent contributes a factor divisible by 4 to σ(m), so that factor is 4 or 4p. If it is 4p, m is a single prime power, but σ(m)≤(3m−1)/2<2m−2 for m>3. If it is 4, the corresponding block is 3¹ and all other block sums multiply to the prime p, so m=3r^a with r≥5 and σ(r^a)=p. Put x=r^a. Then 3x=2σ(r^a)+1, but σ(r^a)≤(5x−1)/4<(3x−1)/2, a contradiction. Thus δ(m)≥6. In particular the sum of all proper divisors of m is at most m−6, so the first alternative m−3 cannot occur. The restricted packet therefore represents the actual E iff p−2 is a proper-divisor subset sum of m. Necessarily σ(m)−m≥p−2 for this to hold; this necessary size inequality alone does not guarantee the subset sum.

The general central-gap two-row criterion in `proper-core-two-row-central-gap.md` remains stronger because it permits all proper divisors of h, not only those divisible by t. These observations neither exclude the rigid branch nor establish that every actual E is representable. No numerical search was used.

## Two-prime squarefree m, prime t

Suppose in addition t=q is a prime and m=qℓ is squarefree with ℓ prime. The shared-factor and Euler-parity conditions force q≡3 mod4 and ℓ≡1 mod4. Since h=q²ℓ, the exact σ(h) identity becomes

    (q²+q+1)(ℓ+1)=2q(qℓ−2),
    (q²−q−1)ℓ=q²+5q+1.

For q≥11 the ratio on the right is strictly between 1 and 2. At q=7 it is 85/41; at q=3 it is 5. Thus the sole algebraically eligible case is q=3, ℓ=5, m=15 and p=7, giving the actual N=2205, h=45, d=12, E=36 and representation E=15+21. Prime-deletion deficiencies are 102, 141, 6 for deletion of 3,5,7 respectively, so N is strictly primitive abundant. This demonstrates an actual shared-factor repair. It does not satisfy the earlier small-deficiency hypothesis d≤p, and gcd(N,E)=9; it is no counterexample to the p-free theorem's gcd-1/3 exclusion.
