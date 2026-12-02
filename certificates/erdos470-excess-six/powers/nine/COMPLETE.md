# Excess six excludes nine squarefree cofactor primes beside a repeated 3

Let n=3ᵃm be odd with a≥2, m squarefree and gcd(m,15)=1. If σ(n)=2n+6, then **m has at least ten distinct prime factors**. The earlier certificates exclude at most eight. The nine-prime prefix certificate forces the first four cofactor primes to be 7,19,23,31. Two independent searches close the last five primes in this note.

## A finite exponent bound

Write X=3ᵃ. Multiplicativity gives X(3σ(m)−4m)=σ(m)+12. Let M be a partial cofactor and S=σ(M), with r cofactor primes still to come. Unless the full cofactor has already been reached, XM is deficient. When 3S>4M, this bounds X<S/(3S−4M). Equality 3S=4M is impossible because 3 does not divide M.

When 3S<4M and the next prime is p, the abundance of the full cofactor requires 3S(p+1)ʳ>4Mpʳ. This gives a finite list of next primes. Coprimality of m with its divisor sum and the fact that 9 does not divide σ(m) prune the list. At two remaining primes p<q, write d=4M−3S>0. The same necessary quadratic inequality gives

    p ≤ P = ⌊(3S+√(3S(3S+d)))/d⌋.

If 3σ(Mp)>4Mp, deficiency implies X≤S(P+1). Otherwise 4Mp−3σ(Mp)≥1, so the condition on the full cofactor Mpq gives q≤3S(P+1). In either case X≤S(P+1)(3S(P+1)+1)+12. Recursing from M=7·19·23·31, S=8·20·24·32 and r=5 with these bounds gives

    X ≤ 259051623744979879808856747740135424012 < 3⁸¹.

The first search therefore tests every exponent from 2 through 80. It uses the existing first-crossing cap implementation in focus19.py in the parent certificate directory.

The second search uses a separate, deliberately coarser argument. For each fifth cofactor prime P, set U=7·19·23·31·P. These nine choices all start below 4/3. Before the first crossing the next prime is less than 4rM, since 3S/(4M)>(p/(p+1))ʳ≥1−r/(p+1). Replace U by 4rU² for r=4,3,2,1. This bounds the cofactor product at the first crossing. A proper crossing gives X≤σ(M), while a crossing at the full cofactor gives X≤σ(M)+12. Both are at most 2⁹U+12. The resulting exponent caps range from 261 to 281. The replay checks all exponents from 2 through each of these caps, including the additional range above 80.

## Exhausting all five remaining primes

Let P be the fifth cofactor prime. Screening 3S(P+1)⁵>4MP⁵, coprimality and the mod-3 restriction gives exactly

    43, 67, 73, 79, 103, 109, 127, 157, 163.

Both programs generate this list. With P and a chosen, let C contain X and the first five cofactor primes, and set A=σ(C)/6, B=C/3. For the four remaining primes p<q<r<t the equation is

    A(p+1)(q+1)(r+1)(t+1) = Bpqrt + 1.

These primes all equal 1 modulo 6 because 23+1 already supplies the unique factor of 3 in σ(n). The equation requires gcd(A,B)=1, and the same coprimality applies to the two products after appending p or q. With k primes left, a partial pair of coefficients b and a allows the next prime u only when au>b(u+1) and b(u+1)ᵏ>auᵏ. The first inequality follows from deficiency of the proper prefix, and the second bounds the contribution of the k ordered primes. The first implementation enumerates p, uses an integer upper bound for q and checks the cubic inequality directly. The second uses a separate prime table and finds both envelope endpoints by bisection.

After choosing p,q, the two terminal primes solve

    (dr−b)(dt−b) = ab−d,    d=a−b>0,

where a=Bpq and b=A(p+1)(q+1). The previously tested four-prime programs in the sibling four-prime-replay directory exhaust the ordered pairs. One uses the cheaper residue progression for the sum or product and the smaller divisors of the right side when direct checks are expensive. The other uses a single sum progression and the larger divisors. Each also has a direct interval for r. The terminal code reports any ordered integer completion satisfying the residues, including composite roots. Its differential controls are in the same sibling directory.

Both methods agree for every P on the number of eligible triples (a,p,q) through exponent 80. There are 121,123 in all. The first search makes 15,441 direct checks and 11,767 product-discriminant checks and factors one remaining integer. The independent search makes 7,890 direct checks and 7,929 sum-discriminant checks and factors two integers. Its coarser exponent bounds require an additional 293,579 triples above exponent 80. The sum residue rules exclude every such triple. Both full searches return zero ordered completions.

## Reproduction

Run the following commands from this directory with assertions enabled. Python 3.9 or later and python-flint are required for the final-tail programs. The first three replay the earlier branches. The next three recompute both complete routes through the five remaining primes. The final command reconciles the published transcripts and verifies each coarse upper exponent against its exact integer bound.

    python -B -I bounds.py
    python -B -I finish23.py
    python -B -I paired.py
    python -B tails_product.py
    python -B tails_sum.py 2 80
    python -B tails_sum.py 81 1000
    python -B -I check_tails.py

Codex prepared this certificate for Pascal Wallisch. It concerns excess six, a repeated factor of 3, and a squarefree cofactor coprime to 15. The general odd weird number existence question remains open.
