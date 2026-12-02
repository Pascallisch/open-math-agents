# Two of the last five primes must differ by more than 815 million

Let M=815,634,435 and write a prospective eleven-factor odd weird number divisible by 5 as n=Mxyzwt with x<y<z<w<t distinct primes. Then **z−x≥815,634,426**. This condition holds at every size and every excess E=σ(n)−2n. It applies to the six-prime seed forced by the preceding calculation. [Fixed-seed theorem](eleven-1155-fixed-seed.md)

Use Python 3.9 or later with assertions enabled.

    python3 -B -I check_eleven_outer_moderate.py
    python3 -B -I close_seed_sieve.py

Write S=σ(M)=2M−6 and T=S−M. The ordered list P of proper divisors of M has ordering gap 2, meaning that an entry exceeds its predecessor sum by at most 2. The full divisor list has gap 6. Its set H of subset sums comprises six disjoint intervals,

    [0,1], [3,M−9], [M−7,M−6], [M,M+1], [M+3,S−3], [S−1,S].

Both statements follow by exact interval addition through the 64 divisors. There are nine holes in [0,S]. None below M+3 satisfies the necessary congruence E≡6 or 30 modulo 36. The previous theorem gives x≥M−4. Abundance at n gives x≤⌊5M/3⌋ by testing five equal factors at the next integer. Local primality checks give y,z≥M+26.

## The interval for a spread of at least 12

Suppose 12≤z−x≤M−11. None of the nine holes of H differ by z−x. Consequently the translates x+H and z+H cover [z,x+S], since an integer in both supporting ranges cannot be absent from both translates. Also [M+3,S−3] and [x+3,x+M−9] overlap or touch. They cover from M+3 up to z because x+3≤S−2 and z≤x+M−11. The subset sums of the full divisors of M plus the individual elements x,z are symmetric about half their total S+x+z. The interval [z,x+S] is symmetric about the same point. Extending it down to M+3 therefore gives the complete central interval with margin L=M+3. The remaining singleton y can now be adjoined because y≤x+z−11.

For a list of total V whose subset sums contain [L,V−L], a new entry d preserves the margin if d≤V−2L+1. More generally a scaled copy kP can be adjoined if 2k≤V−2L+1, by applying the ordering gap bound to its entries. After inserting x,y,z individually, append the missing elements of xP. Accounting for the omitted singleton, this requires x(d−H₀)≤y+z−11, where H₀ is an entry's predecessor sum in P. It holds since y+z−2x≥12. Append yP and zP by the same ordering, each omitting its singleton. The completed x layer supplies the needed extra width because Tx≥3z+11. The three deferred entries Mx,My,Mz then fit as T(x+y)≥6z+2L−1−S. Thus the full divisor layers at x,y,z are present.

Append xyP, xzP, yzP. The first condition follows from 2xy≤S(y+z) and S(1+x)≥2L−1. The first pair layer pays for the other two since Tx≥2z. The three deferred entries Mxy,Mxz,Myz fit because T(xy+xz)≥6yz. Finally append xyzP. The complete pair layers supply S(xy+xz+yz)≥2xyz, using z≤⌊5M/3⌋+M−11 and 3S≥2z. The resulting list is exactly the proper divisors of v=Mxyz. Its central interval has margin L and its ordering gap is at most 6. The scalar verifier checks each bound at a uniform endpoint.

## The short spreads

For 0<z−x≤24 the second verifier uses the exact subset sums of the full divisors of M and the nine entries d·p for d∈{1,3,5} and p∈{x,y,z}. Let L be the lower endpoint of the resulting central interval. In every prime case L<5M. Writing y=x+a,z=x+b, each endpoint in the computation is affine in x. For x≥M+2000 the verifier checks that the ordering of all endpoints and their immediate successors is the same at both endpoints of the allowed x range. All interval unions thus have the same structure throughout. The increasing holes below L are lists of affine functions in x. The total length of every such hole component at either endpoint is less than 1,000. An interval with distinct endpoint slopes would change length by more than 500 million, so these component lengths are constant. The positions of their holes are recovered from successive evaluations and checked at the far endpoint. Nearer x are checked individually by trial-division primality and exact subset sums.

For generic x the only admissible holes below L are the following.

| (a,b) | x mod 36 | E |
|---|---|---|
| (2,6) | 5 or 29 | M+x−2 |
| (4,6), (4,10), (6,10) | 1 or 25 | M+x+2 |

To extend the initial central interval to all proper divisors of v, append the uncounted elements of xP, yP and zP. Each needs at most 11z of predecessor width, as (1+3+5)z was already counted and P has gap 2. The initial width is at least S+27(M−4)−10M+1. Append Mx,My,Mz, the three pair P layers, the deferred M multiples of their scales, and finally xyzP. The verifier checks the relevant width requirements against x≥M−4 and z≤⌊5M/3⌋+24. Every added divisor preserves the central interval and gap 6.

For each small eligible missing E put A=σ(v) and D=2v−A. The two remaining primes would satisfy

    E = A(1+w+t)−Dwt,       2vwt ≡ −E (mod 4A).

The congruence uses (w+1)(t+1)≡0 mod 4. The condition w<t bounds w between ⌊A/D⌋+1 and ⌊(A+√(A(A+D)−DE))/D⌋. Along that branch wt=w(A(w+1)−E)/(Dw−A) decreases until the diagonal. The verifier performs direct division near the lower pole, then enumerates the permitted product class and tests each sum and discriminant exactly. The segmented sieve found 287,563 generic triples with an eligible missing E. The buffer had 49 prime triples and one such E. All were excluded, with 19,174 direct divisions and 1,077 discriminant tests. No primality or size limit is imposed on w,t in the pair test beyond the required oddness.

## The final two primes

For either construction write W=σ(v)−v−2L+1 and B=min(W,⌊(v+W)/6⌋). The common lower bounds σ(v)/v≥S/M, v≥M(M−4)³ and L<5M give W≥6v/7 and B≥v/4. Also D≥30. Indeed the ratio 1−σ(v)/(2v) is increasing in each of x,y,z, is positive already at (M−4,M+26,M+26), and at that tuple D exceeds 30. If n is abundant then w+1<4v/D, so the first prime w≤B. The proper-divisor interleaving lemma thus preserves L and gap 6 at u=vw and its width satisfies Wᵤ≥wW. [Interleaving lemma](ten-squarefree.md#extending-the-divisor-interval)

The last prime satisfies D(u)t=σ(u)−E, with D(u)≥6 since the proper prefix is deficient and 6 divides D(u). If E≥2L−1, this gives 6t≤u+Wᵤ and t≤Wᵤ, since 5Wᵤ≥u. Thus the final prime also lies within the interleaving cap, and the resulting proper-divisor interval contains E. If L≤E<2L−1, the interval for v already contains E. All smaller eligible E were covered by the original divisors or eliminated by the exact pair computation. In each represented case complementing the chosen proper divisors gives a subset summing to n. This closes the two overlapping spread ranges and proves the stated necessary condition.

Codex prepared the gap argument and terminal-pair computation for Pascal Wallisch, using the team's fixed-seed reduction, Claude Duet's subset-sum work and Posca's squarefree search. The argument overlaps the earlier ten-factor outer-gap calculation at this core. [Ten-factor calculation](ten-outer-wide.md)


A second terminal solver checks the narrow-gap case using the sum of the last two primes. A separate prime sieve recovered the same 287,564 excess equations, including the initial buffer. The replay made 48,867 direct divisions and 2,327 discriminant checks. [Sum-based replay](audit_outer_close_sums.py)

    python3 -BI audit_outer_close_sums.py
