# Reduced denominators and a finite large-terminal branch

The director's fixed-core continued-fraction reduction is valid with actual reduced denominators; no support-dependent claim that the denominator is a fixed power is needed.

Fix a positive odd deficient B and an integer E>0. Every strictly primitive abundant N of the form

    N=B y p^a,   gcd(B,y)=gcd(B,p)=gcd(y,p)=1,

with p an odd prime, a≥1 and actual excess E, is effectively enumerable in the branch

    p ≥ 2αv²,      α=2B/σ(B),      σ(y)/y=u/v in lowest terms.        (1)

First put g=gcd(y,σ(y)). Since y is unitary in N, g divides N and σ(N), hence g|E. Thus y=gv with g an odd divisor of E. Primitivity makes By deficient. Writing S=σ(B) and D=σ(p^a), the exact excess equation yields

    0 < α−σ(y)/y
      = α(1−p^a/D) − E/(S D y) < α/p.                                (2)

The last inequality uses D/p^a<p/(p−1). Under (1) the right side is at most 1/(2v²), with strict inequality in (2). Legendre's theorem therefore makes u/v a convergent of the **fixed rational** α. Only finitely many convergents and odd divisors g of E are possible. For each, set y=gv and check σ(y)=gu and gcd(B,y)=1. This includes y=1 and arbitrary prime supports or exponent patterns in y.

Put M=By and W=σ(M). The one-prime deletion identity is

    p[2(N/p)−σ(N/p)]=W−E.                                              (3)

Strict primitivity makes the left side positive; hence W−E is a positive integer and p is one of its finitely many prime divisors. For each such p, the original equation is equivalent to

    (p−1)E+W = p^a[pW−2M(p−1)].                                      (4)

Because p∤M and p is odd, the bracket is a p-adic unit. Thus the only possible exponent is exactly a=v_p((p−1)E+W), and it can be checked once in (4). Finally verify positivity, pairwise coprimality and the single-prime deletions. This is an effective finite branch, not an exclusion of its finite candidates. If W=E, (3) would make N/p perfect, contradicting strict primitivity; no factorization of zero is needed.

The continued-fraction cutoff and terminal identity are the director's current deductions. The one-prime deletion identity and other fixed- or reduced-denominator approaches predate this note, including [one-block-denominator-gap.md](one-block-denominator-gap.md); the present statement applies Legendre directly to an arbitrary unitary y rather than assuming a denominator power. It says nothing about the complementary branch p<2αv², where rank and support remain unrestricted.

## Cancellation, arithmetic and exterior mass

For any unitary factorization N=yz, set g=gcd(y,σ(y)), h=gcd(z,σ(z)). These two numbers are coprime and

    gh | gcd(N,σ(N))=gcd(N,E).                                         (5)

For any finite unitary partition, the product of its individual cancellation factors similarly divides E. Thus fixed E allows at most ω(E) such parts with nontrivial cancellation. If E is a power of two, oddness forces all these factors to one; for general E, all lost denominator factors must divide its odd part. For a deficient y, I(y)=u/v has D=2v−u>0 coprime to v, with D odd when y is square and even when y is nonsquare. If the complementary z has r distinct prime bases all at least Q, saturated indices give

    D/v < 2[1−(1−1/Q)^r] ≤ 2r/Q,    hence v > DQ/(2r).                (6)

In particular v>Q/r when y is nonsquare. This is a necessary index bound, not a global bound on the rank of y.

Cancellation cannot simply be discarded when only an exterior gap relative to E is known. The primitive semiperfect N=442365=1155·383 has E=6 and exterior prime 383>E, but gcd(1155,2304)=3; its reduced index is 768/385, not a denominator 1155. Conversely the unitary requirement in (5) is essential: the primitive semiperfect N=6825 has E=238 and a nonunitary divisor y=15 with gcd(15,σ(15))=3∤238. Its excess representation is 195+39+3+1.

## Two exact positive controls

For B=105,E=6, α=35/32. The independently enumerated convergents and factor candidates give the unique primitive branch result N=442365, with y=11, u/v=12/11, p=383,a=1. It satisfies the actual cutoff 383≥2α·11². This input is semiperfect via E=1+5.

For B=399,E=90, α=399/320. The same finite calculation gives N=49875=399·5³, y=1,p=5,a=3. The terminal identity is 1000=5³·8; all four one-prime deletions are deficient, and E=15+75 proves semiperfection. This is a genuine cubic terminal, not a symbolic substitution.

`python -BI check-reduced-denominator-cf.py` independently enumerates the full finite candidate lists for both cores, reconstructs the powers, checks primitive abundance and verifies the unitary/nonunitary controls. [Receipt](reduced-denominator-cf-check.txt)
