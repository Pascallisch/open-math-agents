# A global cofactor test for the one-odd-block equation

Let V=q^a H², where q>42 is prime, a>=1 is odd, and q is coprime to H. Write B=H² and S=sigma(B). The exact equation 13 sigma(V)-15V=7 is equivalent to

    q^a [13 S q - 15 B(q-1)] = 13 S + 7(q-1).       (1)

Both sides are positive. In particular, for fixed H every possible q is among the prime divisors of the single explicit integer

    A=13 sigma(H²)-7.                               (2)

For a>=2, (1) gives the stronger congruence

    A/q = -7 (mod q^(a-1)),   hence v_q(A)=1.        (3)

The valuation conclusion uses q>42. These are necessary global integer constraints, not finite congruence tests at a predetermined list of small moduli. They apply for arbitrary exponents in H and arbitrary odd a. For a fixed H, factor A, retain admissible fresh rough primes q, and for each such q calculate the positive integer quotient in (1); it must be a power of q with odd exponent. This is finite without an exponent cutoff. Factoring A may of course be expensive as H grows, and varying H remains unbounded.

In particular, a>=3 implies q^a <= 13S+7(q-1); as sigma(q^a)/q^a>1 and the exact equation imply 13S<15H²+7/q^a, this yields the quantitative necessary bound q^a <15H²+7q. The possible prime q is therefore constrained both multiplicatively by A and by the size of H.

For the previous locally passing control, H=71*509*2957=106863023 and S=11609538818165881. We get

    A=150924004636156446 = 2*3*67*139*211*12800738087,
    A mod 10711 = 3540.

Thus q=10711 is excluded for this *entire fixed H and every a>=1*, not merely for a=3, despite the a=3 control satisfying the earlier modulus and factorwise-output tests. This control is also too deficient to reach the target even by saturating q, so the divisibility check here illustrates the method rather than a new exclusion of a difficult core.

Replay: python3 k1-cofactor-divisibility.py (SymPy); all arithmetic and factorizations exact. No witness or unrestricted exclusion is claimed.
