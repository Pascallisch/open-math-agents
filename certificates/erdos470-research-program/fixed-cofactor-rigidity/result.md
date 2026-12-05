# At excess two each fixed cofactor permits at most one fresh odd prime power

Write E(N)=σ(N)−2N. For any fixed odd deficient H, at most one odd prime power rᵇ with r∤H can satisfy E(Hrᵇ)=2. Such an equality would settle the existence of an odd weird number. Both the number of distinct primes in H and their exponents are unrestricted. The set of possible H remains unbounded.

More generally let S=σ(H), d=2H−S, and choose a target 0<e<S. At most one singleton and one repeated prime power can work. If both work, writing the singleton as p and the other power as qᵇ, then

    q−p = 1+floor(e/d),      q divides d exactly once,      e>d≥q.

Hence there is at most one completion if e≤d, if the new primes are all greater than e, or if d(d+1)≤2H. This applies to every possible positive excess of a strictly primitive Hrᵇ because E(Hrᵇ)=rE(Hrᵇ⁻¹)+S<S. For H=1 every fresh power remains deficient.

## Two calculations decide a given cofactor

The singleton equation gives p=(S−e)/d. Check divisibility, odd primality and freshness. At e=2 the equivalent formula p=2(H−1)/d−1 requires d|(H−1) for an odd prime p. It holds whether or not H is squarefree.

If b≥2, positivity and e<S force the previous power to be deficient. The increasing-axis identity E(Hqʲ)−E(Hqʲ⁻¹)=qʲ⁻¹(2H−dq) shows that q lies strictly between S/d and 2H/d. These endpoints differ by one. If 2H/d is integral there is no repeated candidate; otherwise q=floor(2H/d) is the only integer in the interval. Check odd primality and q∤H. The remaining identity is

    (2H−dq)qᵇ = S+e(q−1).

Since q∤2H, the coefficient on the left is positive and prime to q. Thus b is exactly the q-adic valuation of S+e(q−1). Removing this power from the right must give 2H−dq. This decides every exponent with one division test. [Executable](complete.py)

If both branches succeed, the singleton formula gives S=dp+e, the open interval gives q−p=1+floor(e/d), and d cannot divide e. Since p and q are distinct odd primes, their difference is at least two, so e>d. Subtracting their two excess identities gives d(qᵇ−p)=Sq(1+⋯+qᵇ⁻²). The left factor qᵇ−p is prime to q, hence q|d. Freshness gives q∤S=2H−d. The geometric sum is 1 modulo q, so q divides d exactly once. It follows that 2H<d(q+1)≤d(d+1). For e=2 and d≥2 a collision is impossible. If d=1 the repeated-base interval has integral endpoints. The strict gap and excess-two collision step were checked in Lean. [Formal arithmetic](../synthesis/CofactorRigidity.lean) · [Independent mathematical audit](fresh-prime-power-cofactor-rigidity.md)

## An actual collision and an exact congruence certificate

The general two-branch allowance is real. For H=15,147=3⁴·11·17, S=26,136 and d=4,158, both 5H and 7²H have excess 5,346. Their proper-divisor representations of that excess are respectively 891+4,455 and 1,377+3,969. Only the second completion is strictly primitive. Both teams located the example and the director checked each representation independently. A separate test compared the direct formulas with enumeration of 12,478 exact (cofactor, excess) pairs on 100 small odd deficient cores. It reproduced all nine completions in that window. [Control and derivation](cofactor-rigidity-collision.md) · [Replay](replay.py)

For any strictly primitive odd abundant N=Hqᵇ, its excess satisfies 0<E<S<2H. Consequently any 0<e<2H with the same parity as σ(N) and σ(N)≡e modulo H already equals E. The parity lifts the congruence to modulus 2H, and the allowed interval has length less than 2H. In particular, on an odd nonsquare primitive candidate the congruences for excess two at the complete prime powers in H force the omitted block's congruence as well. The residue still depends on the actual divisor sum. This certificate and the fixed-cofactor uniqueness test leave a genuine search for an H meeting the exact equation. [General certificate and limitations](omitted-prime-block-equality.md)

The director derived the uniqueness argument, the valuation test and the congruence certificate. Team Nonexistence independently audited both arguments. Team Existence gave the squarefree singleton divisibility criterion and the explicit semiperfection certificates for the collision. The length-one interval for the repeated base is from the earlier work of Team Existence and the director. [Earlier source](../synthesis/LastPrime.lean)
