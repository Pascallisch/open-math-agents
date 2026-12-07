# Moving-cofactor congruences and an unbounded negative-control family

Internal construction and independent exact arithmetic, 2026-12-07; no Dot approval. This is a counterfamily to a residue-based approach, not an E942 solution. The two explicit probable-prime tests below are not certificates.

Let G=317⁴·631 and r=953. Set

    a=104 sigma(G) sigma(r²) = 605342824863301205824,
    b=105 G r²             = 607633218947994367695.

Direct integer arithmetic gives gcd(a,b)=gcd(a,19)=gcd(a+19,b)=1 and b>a. For any positive V coprime to G r, the actual repeated-block defect is k=bV−a sigma(V). An E942 solution of shape Q=G V r² s with s fresh prime must have k(s+1)=bV−157. At target k=19 this requires

    bV−a sigma(V)=19,
    bV=157 (mod 19),
    s=(bV−176)/19 prime and fresh.

The exact defect equality in particular gives the coupled necessary congruences

    V = 19/b (mod a),    sigma(V) = −19/a (mod b).

All divisions in these congruences are by units. The next construction meets both coupled congruences and terminal integrality on the same moving integer V, with genuine divisor sums, while the exact defect diverges.

For any j>=0 choose 2j distinct sufficiently large primes as pairs u_i,w_i with

    u_i=w_i=1 (mod 19a),
    u_i=1 (mod b),  w_i=−1/2 (mod b).

All classes are units, so Dirichlet's theorem supplies infinitely many distinct primes in each. Put V0=product(u_i w_i). Then V0=1 (mod 19a) and sigma(V0)=1 (mod b). Choose the primes sufficiently large that bV0>a sigma(V0), possible since b>a and sigma(V0)/V0 can be made arbitrarily close to 1 for each fixed j.

Choose a further prime t in the unique CRT class

    t=19/b (mod a),
    t=−1−19/a (mod b),
    t=157/b (mod 19).

The displayed gcd conditions make this a unit class modulo 19ab, so Dirichlet gives infinitely many such t, avoiding G,r,V0. For V=V0 t, sigma(V)=sigma(V0)(t+1) exactly, and all three congruences hold. Its rank is 2j+1. The defect is

    k=(bV0−a sigma(V0)) t − a sigma(V0),

which exceeds 19 for all sufficiently large t. Therefore s=(bV−176)/19 is an integer and the residual obtained by formally treating s as a singleton is

    a sigma(V)(s+1)−b V s−157 = (19−k)(s+1) < 0.

No claim is made that s is prime throughout this family. It proves that even the simultaneous input, actual-output, and terminal integrality congruences do not enforce the needed equality, at unbounded cofactor rank and with the correct deficiency sign.

An explicit j=0 control: CRT has class x=2318956682502489892250956009093695480791293 modulo m=6988701775536434495569048448091624697657920. At t=x+16m,

    V=t=114138185091085441821355731178559690643318013,
    s=3650218569040959301691609655759315418787731868883310605828357361,
    k=261421423970235335016440441824620049470628596014513736237876499.

SymPy isprime returns true for both V and s; for these sizes this is a probable-prime check, not a supplied proof. Conditional on their primality the actual sigma of Q=G V r² s is sigma(G)(V+1)(r²+r+1)(s+1), and exact integer replay gives gcd(Q,sigma(Q))=gcd(sigma(Q),105·157)=1 and original residual

    104 sigma(Q)−105Q−157 =
    −954245336121282362149993886198731078294228966226441127956828105238532841770620807849337193109570489357100049726841565454645760.

## Genuine-prime terminal controls with an arbitrarily small relative deficit

Director's exact terminal bound, independently checked: fix one selected V0 and define A=a sigma(V0), B=bV0, δ=B−A>0. For t prime and d=δt−A, exact equality with terminal s requires

    d s=A(t+1)−157,
    s−A/δ = (AB−157δ)/(δ d).

Since A>157 and δ<B, C=AB−157δ>0. If d>C, the right-hand side is positive and less than 1/δ, but any positive difference between an integer and A/δ is at least 1/δ. Thus no integer s exists, including when δ divides A. Credit: director.

For every ε>0 one can choose a finite product V0 of the paired seed primes above with 0<δ/B<ε/2. To see this, take two infinite sequences in the fixed unit residue classes for u and w. The sum of their reciprocal primes diverges. The paired factors (1+1/u)(1+1/w) tend to 1 and their logarithms have divergent sum. Greedily multiply the next pair whenever doing so keeps sigma(V0)/V0 below b/a. The limit reaches b/a: otherwise the remaining gap is positive and eventually all sufficiently small pair factors fit, contradicting divergence. Distinctness and avoidance of finitely many fixed primes can be imposed.

After choosing V0, let M be any squarefree product of primes ell>=5 avoiding 19ab, 157, A, B and δ; such M can be arbitrarily large. For each ell|M choose t modulo ell avoiding 0 and the roots of δt−A=0 and A(t+1)−157=0. At most three classes are forbidden, so one exists. Combine these choices with the previous unit CRT class for t, and choose t prime sufficiently large using Dirichlet. Then for each ell|M prescribe the nonzero class

    s = [A(t+1)−157]/[δt−A] (mod ell).

CRT and Dirichlet give arbitrarily large primes s in these classes, fresh relative to G,V0,r,t. Their true divisor sums are t+1 and s+1, and the actual original residual obeys

    F=104 sigma(G V0 r² t s)−105 G V0 r² t s−157
     =A(t+1)(s+1)−B t s−157 = 0 (mod M).

Taking t beyond the director's terminal bound and t,s sufficiently large ensures −ε<F/(Bts)<0. Thus genuine prime terminal blocks can give exact divisibility of the actual residual by arbitrarily large chosen moduli and arbitrarily small relative deficit, while actual equality is impossible for that prefix. This does not assert the other E942 gcd filters for this construction.
