# Euler-block character and both-sign output quota for the E8 precursor

Internal existence-lead reconstruction, 7 December 2026. The director discovered the character identity, the Euler-height restriction and the divisor-count strengthening; the existence lead independently checked them and supplied the bare-order control. The prior cyclotomic primitive-output facts are recorded in `existence/even-cyclotomic-count.md`. Independent review and Dot approval are outstanding. This is conditional on the exact E8 precursor, not a completed search or a witness.

Assume p>7 is prime, t=p-2, M=t²+t-1 and sigma(M)=2t². Then M=q^b z² with q prime, b=1 mod4, q=1 mod4 and gcd(q,z)=1. For every odd prime ell|t, M=-1 mod ell and ell does not divide M. Hence

    (q/ell)=(-1/ell)=(ell/q),

where b is odd and the second equality uses q=1 mod4. For every positive odd integer L supported on t,

    (L/q)=(-1/L).

If L=1 mod q, it follows that L=1 mod4. Put n=(b+1)/2, which is odd. For every odd divisor d|n, the integer L=sigma(q^(d-1)) divides sigma(q^b), is odd, is 1 mod q, and is d mod4. Thus every divisor d of n is 1 mod4, so every prime dividing n is 1 mod4. In particular 3 does not divide b+1.

More strongly, every prime ell dividing sigma(q^(d-1)) has odd multiplicative order ord_ell(q), so (q/ell)=1. The actual-equality character identity then forces ell=1 mod4 individually, even if its exponent in the output is even. This individual assertion uses the precursor equation, not odd order alone.

## Minus and plus cyclotomic factors

For each divisor d>1 of n, both Phi_d(q) and Phi_(2d)(q) divide sigma(q^b). Each has a primitive odd prime output of order exactly its index; all 2(tau(n)-1) outputs are distinct. The only possible exceptional cyclotomic prime has valuation one and cannot exhaust the value. They all divide t. Since the already established q=2 mod3 gives ord_3(q)=2, none of these outputs is 3. Therefore

    omega(t) >= 1 + 2(tau(n)-1).

In particular the bound applies to all prime-power divisors of n and is stronger than 1+2 Omega(n). For the minus factors, the equality-dependent individual restriction above makes every output prime 1 mod4. The plus factors supply the second distinct primitive output per divisor; no additional individual 1 mod4 assertion is made for them.

LTE also gives v3(sigma(q^b))=v3(q+1), since 3 does not divide n. This is an exact contribution to the total 3-adic output budget 2v3(t), not a claim that other blocks contribute nothing.

## Bare-order countercontrol

For q=101 and d=5,

    Phi_5(101)=5·31·491·1381,
    Phi_10(101)=11·9367291.

The primes 31 and 491 have exact order 5 but are 3 mod4, whereas Phi_5(101) as a whole is 1 mod4. Therefore odd order alone does not force individual output primes to be 1 mod4. Under the actual precursor equation, however, the character identity does force it, so q=101 with 5|n is excluded. `terra-e8-euler-character-control.py` checks the factorizations, primality, orders and residues. This is a control on the filter, not a precursor candidate.
