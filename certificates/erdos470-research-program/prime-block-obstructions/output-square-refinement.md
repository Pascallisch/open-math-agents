# A stronger bound on repeated prime factors of σ(N)

For every fixed E>0, if N is odd and weird, σ(N)=2N+E, and r is an odd prime with r²|σ(N), then

    r ≪_E N^(5/17).

The implied constant depends on E. This improves the [first cube-root bound](shift-prime-spectrum.md). It allows any number of prime factors and arbitrary exponents. Two different prime powers supplying the same r impose additional divisibility conditions on the remaining cofactor. Only in the pair of exponents 2 and 4 do we need both of those conditions simultaneously.

The director and Team Nonexistence independently obtained the two-block congruence and the [preliminary 7/23 bound](output-square-prime.md). Team Existence independently checked that bound and gave a second argument for excluding bounded cubic-size families. The director derived the two further simultaneous congruences below. Team Nonexistence independently checked the exact identity, the error terms and the resulting exponent. The argument concerns a necessary condition and makes no assertion that a qualifying N exists.

## Reduction to two even exponents

Put L=max(1,N/r³). All implicit constants in this proof may depend on E. It suffices to show r≪L^(5/2). Indeed for large r this forces L=N/r³ and yields the stated exponent. Suppose to the contrary that there is a sequence with r/L^(5/2) tending to infinity. All subsequent asymptotic estimates refer to this sequence. Both bounded r and any separate case with N≫r^(7/2) satisfy the desired conclusion.

For a full input prime power P=p^e put F=σ(P). A block supplies r if r|F. The full reductions and singleton calculations are in the [preliminary proof](output-square-prime.md). If e≥2 and F is a multiple of r², then N≫r⁴. A singleton p whose p+1 is divisible by r² has 2(N/p)≡E mod r²; the exceptional equality makes the cofactor perfect, and otherwise N≫r⁴. An odd-exponent supplier with e≥3 also gives N≫r⁴, by the factorization of F and K≡Ep(p−1) mod r in the preliminary proof. Two singletons give N≫r⁴. For a singleton together with an even-exponent supplier the preliminary proof gives N≫r^(7/2). For an even supplier F=sr with r∥F, it gives s≪√L: the integer K is either ≥r/2, yielding N≥K F²/6, or already N≫r⁴. We can therefore select two distinct even-exponent suppliers. Denote their bases by p,q, their exponents by e,f, their divisor sums by sr,tr, and the rest of N by T. Thus s,t≪√L, s,t≥1 and (T,pq)=1.

If e=f=2, p and q are the two distinct roots of X²+X+1 mod r for large r: both p,q≪(√L r)^(1/2)=o(r), so they cannot be equal modulo r. Their sum is r−1, contradicting p+q=o(r). Otherwise one exponent is at least 4, and pq≪L^(3/8)r^(3/4)=o(r). As both p·p^e and q·q^f equal 1 mod r, r divides 2T+Epq. Write 2T+Epq=vr. The positive integer v is coprime to pq since p,q are odd, different from r, and T is coprime to both. As Epq=o(r), T≥vr/4 eventually. This gives stv≪L from N≥(2sr/3)(2tr/3)T.

Write D=(p−1)s+(q−1)t. Expansion of pq(2N+E) mod r² gives the integer

    Z=(EpqD−v)/r.

More precisely, multiplicativity yields

    pq st σ(T)=(vr−Epq)(p−1)(q−1)st+vD−Z.                (1)

Also p|(Z+sv), since sr≡1 mod p. This divisible integer is positive, because Z>−v/r. The analogous fact holds at q.

## All pairs except exponents 2 and 4

For (4,4), the residues of p,q have order five modulo r for large r. In the group of order five they are distinct nonidentity elements. Neither is the other's inverse since pq<r and pq>1. If q≡p², smallness p²<r gives q=p², impossible for two prime bases. If q≡p³, the same reasoning gives p=q². This exhausts the group.

If e,f≥4 and one is at least 6, order the bases so e≥4, f≥6. Then |EpqD−v|≪L+L^(5/6)r^(2/3)=o(r), using p≤(sr)^(1/4), q≤(tr)^(1/6). Its reduction modulo p is −v≠0, impossible for a multiple of r.

If e=2, f≥6, use p(p−1)=sr−2p−1 and the positivity and divisibility p|(Z+sv). Since p is comparable to √(sr), we obtain

    1 ≤ (Z+sv)/p ≤ E s² q/p + E t q²/r + sv/p
       ≪ L^(5/6)r^(−1/3)+L^(2/3)r^(−2/3)+L r^(−1/2)=o(1).

Here q≤(tr)^(1/6) and sv≪L/t. Thus only e=2,f=4 remains.

## The pair of exponents 2 and 4

Now p is comparable to √(sr) and q to (tr)^(1/4). In particular p/L tends to infinity and q/(s+t) tends to infinity. Define three integers

    z=Z−E s²q=[Epq(t(q−1)−2s)−E s q−v]/r,
    j=(Z+sv)/p,                     k=(z+t v)/q.

Indeed tr≡1 mod q and rz≡−v mod q. Also j>0. Since q/(s+t) tends to infinity, p tends to infinity and v/r=o(1), the displayed expression shows z is positive eventually and z≪s^(1/2)t^(3/2). Positivity follows, for example, from its leading term Eptq²/r being bounded below by a positive constant and the other terms having vanishing relative size. Hence k>0.

From (1) we get Z≡vD mod st. Reducing j p=Z+sv modulo t and using p>t gives j≡sv mod t. Reducing kq=Z−Es²q+tv modulo s and using q>s gives k≡tv mod s. The inverses exist because p,q are primes.

The inequality jp≥p and z+sv≪L=o(p) give p≪s²q. Thus r≪s⁶t. Also q≤kq≪s^(1/2)t^(3/2)+L/s. If the second term dominates along a subsequence, r≪L⁴/(s⁴t). Multiplying with r≪s⁶t gives r²≪s²L⁴≪L⁵, contrary to the hypothesis. Consequently r≪s²t⁵ as well.

Let A=(tv−k)/s, B=(sv−j)/t. These are integers and

    v²−AB = v j/s + v k/t − jk/(st).

The sum of the two positive terms tends to zero. To see this, use the displayed definitions of j,k and the bound on z. In vj/s the contribution v z/(s p) is at most a constant times v z/(t q) since tq/(sp)≪t^(5/4)/(s^(3/2) r^(1/4))=o(1). We also have v²/p≤v²/q eventually. The two remaining upper bounds have the form

    v s q/p + v z/(t q) ≪ L/(r^(1/4) s^(1/2) t^(3/4)),
    v²/q ≪ L²/(r^(1/4) s² t^(9/4)).

Taking the two known bounds r≪s⁶t, r≪s²t⁵ to powers 1/28 and 1/7 respectively gives s^(1/2)t^(3/4)≫r^(5/28). Taking them to powers 11/56 and 23/56 gives s²t^(9/4)≫r^(17/28). The last two upper bounds are therefore O(L/r^(3/7)) and O(L²/r^(6/7)), both tending to zero.

For large r we have 0<j/s<v and 0<k/t<v. Hence v²−AB is strictly positive and bounded above by vj/s+vk/t<1. This contradicts integrality and completes the proof.

The [integer checks](check_block_pair.py) reproduce (1) and both simultaneous divisibilities on actual divisor sums. They include positive-excess abundant controls; the controls serve to test the algebra.
