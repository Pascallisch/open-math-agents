# Exact terminal inverse for strict exponent-primitivity

Let N=∏p^{a_p} be abundant with E=σ(N)−2N>0. Multiplicativity gives the exact identity

    σ(N/p)−2N/p = [E−σ(N/p^{a_p})]/p.

Therefore every one-exponent decrement is **deficient** exactly when

    E < min_{p^{a_p}||N} σ(N/p^{a_p})
      = σ(N) / max_{p^{a_p}||N} σ(p^{a_p}).

If the last appended block p^a has the largest block divisor sum, it suffices to check N/p. This can be guaranteed in the director's fixed-exponent satellite construction by taking appended bases in increasing order and larger than all fixed block sums. This is a statement about strict exponent-primitivity, not about weirdness or the size of absolute excess.

For a deficient fixed prefix H coprime to p, write S=σ(H), d=2H−S>0. For a≥2 the necessary and sufficient condition for N=Hp^a to be abundant while N/p is **deficient** is especially sharp. Put

    p=floor(S/d)+1,   R=S mod d.

It requires p to be a fresh prime, R>0, and the strict inequalities

    R p^{a−1} < S < R p^a.                              (1)

There is at most one possible p and, for that p, at most one possible exponent a. The latter is the unique power p^a in the open interval (S/R,pS/R), when one exists. Proof: E=[Rp^a−S]/(p−1). For 0<E<S, the two inequalities (1) follow, while the terminal-base determination follows from S/d<p<1+S/d. Conversely these conditions give 0<E<S. This repackages the project's earlier one-block inverse and strict-deletion conditions, with no priority claim.

For a prescribed exponent 22, the test is Rp^21<S<Rp^22. Thus choosing an AP prefix reduces the final strict crossing to a concrete near-integer condition on S/d; the accompanying large-prime AP requirement is p≡−1 mod M. For a prescribed absolute excess E₀, one must additionally have Rp^a=S+(p−1)E₀, one exact power equality. The interval has not been shown attainable for the high-gap prefixes. A numerical index crossing or small relative excess alone does not guarantee it, and the condition does not make the true excess equal E₀.

## Nonabundant endpoint

If the weaker requirement is N/p nonabundant, then E≤S. In addition to p=floor(S/d)+1, R>0, and Rp^{a−1}≤S<Rp^a, there is a boundary case when S/d is an integer: p=S/d, a=2 and E=S. Then Hp is perfect and N/p is not deficient. For example H=2,S=3,d=1,p=3,a=2 gives N=18, E=3, and N/p=6 is perfect. This even example checks the endpoint without asserting the existence of an odd perfect predecessor.

The replay `terminal_strict_control.py` verifies three small odd semiperfect strict controls. For example, H=325 has S=434,d=216; p=3,R=2,a=5, giving N=78975 and E=26. Its p^a block has the largest divisor sum, so every exponent decrement is deficient. Nevertheless E=1+25 is a proper-divisor sum, proving semiperfection. H=45,p=7,a=2 similarly gives N=2205, E=36=1+35. These establish nonvacuity of the strict inverse but are not weird-number candidates.

Director synthesis: the companion finite-difference modular-control theorem shows that this narrow strict exponent-22 interval is attained at arbitrarily large primes, with the stated progression and fixed-modulus constraints, by taking the largest appended block and omitting it. It does not satisfy the extra absolute-excess equality at the target: the constructed true excess grows and is represented. [Strict control](strict-all-moduli-semiperfect.md)
