# A concrete six-prime search after 7,11,19,61

For n=3⁶m with squarefree m, ten cofactor primes and initial primes 7,11,19,61, write A=21,685,120 and B=21,686,049. The six remaining primes are ordered and each equals 1 modulo 6. A solution of

    A∏(p+1) = B∏p + 1

gives n=3B∏p and σ(n)=2n+6. Its only divisors at most 6 are 1 and 3, so a solution would be an odd weird number.

The six-prime product is 1,121,207,071 modulo 4,163,543,040. Indeed every p+1 is even, so B∏p≡−1 modulo 64A, and ∏p≡1 modulo 3. If T is the product of the six primes, expanding ∏(p+1) gives (B−A)T+1 greater than A times the sum of its six fivefold products. By AM–GM, n>3B(6A/(B−A))⁶>4.91004×10³⁸. With smallest new prime p=23,371 one can apply the same inequality to the five remaining primes, which gives n>1.20696×10⁵².

## The closest compatible deficient prefix

Write p<q<r for the first three new primes, a=Bpqr, b=A(p+1)(q+1)(r+1) and D=a−b. Call a triple compatible when the three primes are 1 modulo 6 and gcd(a,b)=1. Every six-prime solution has a compatible triple and D>0 because its proper prefix is deficient. **The smallest attainable positive D is 384,331, uniquely at p=23,761, q=1,327,561, r=728,549,539.**

For a fixed p, put z=A(p+1), w=Bp, g=w−z. Compatible deficient triples satisfy g>0. Thus p>A/(B−A). To look for D≤H, the necessary cubic inequality Bp³−A(p+1)³≤H bounds p above. If this inequality fails, even the repeated triple (p,p,p) is deficient by more than H. Increasing any of its prime entries then increases its deficit. In the same manner, q must satisfy

    q > max(p,z/g),     wq²−z(q+1)² ≤ H.

For each surviving pair put c=wq, f=z(q+1) and d=c−f. The candidate deficit for a third prime r is dr−f. The first search scans all eligible p,q using a quadratic upper bound for q, advances r by six from its first permissible value, and reduces H each time it finds a smaller compatible prime seed. Beginning at H=100,000,000 gives the asserted unique minimizer.

A separate replay fixes H=384,331, uses a different sieve, and obtains the q limit by integer bisection. It enumerates the deficit directly with D≡d−f modulo 6d and D≥max(1,d(q+1)−f). The range p≤70,028 and this q bound contain 4,252,814 coprime pairs. Only three integers r pass the deficit and coprimality tests. The replay checks primality by trial division and recovers precisely the stated triple.

For the minimizing triple,

    a = 498377838675786207060915531,
    b = 498377838675786207060531200.

Its fixed prefix has n₀=3a=1,495,133,516,027,358,621,182,746,593 and σ(n₀)=2n₀−2,305,986. The remaining three primes u<v<w must satisfy b(u+1)(v+1)(w+1)=a uvw+1. Thus u>b/D and the corresponding AM–GM bound gives n>3a(3b/D)³>8.80245×10⁹¹.

## Tests for a full witness

For each u beyond the pole, let a′=au, b′=b(u+1) and x=a′−b′=Du−b. For compatible u and positive x one has

    (xv−b′)(xw−b′) = a′b′−x.

The extension check allows every eligible prime u with 0<x≤10¹¹ and every second deficit j=xv−b′ with 0<j≤10¹³. The ordering v<w bounds j below the square root of the right side. The residue of j is determined modulo 6x by v≡1 modulo 6. Exact division recovers w whenever j divides the right side. There are 1,885 eligible u and 227,364 divisor values to check in this rectangle. None gives an ordered completion. A larger search covers x≤10¹² and j≤10¹⁶, with 18,605 prime choices and 298,380,366 exact divisibility tests. No j divides its hyperbola constant in that rectangle.

One further test places no upper bound on u. Fix the penultimate deficit j=a uv−b(u+1)(v+1), so j≡1 modulo 6. In a full completion, a uv and b(u+1)(v+1) both equal 1 modulo j. Consequently j is coprime to ab, and (ab+b−a)²−4ab² must be a square modulo j, since it is congruent to (ab)²(u−v)². Excluding negative Jacobi symbols leaves 44 values of j≤1,000, including j=1. The identity (Du−b)(Dv−b)=ab+Dj gives 1,284 divisors across their certified factorizations. None yields an ordered pair u,v in the requisite residue classes. This covers every positive penultimate deficit through 1,000 for the fixed triple, however large the final three primes are.

The complementary upper band for the smallest new prime is also finite. The strict envelope A(p+1)⁶>Bp⁶ gives p≤140,057. A separate computation exhausts all completions for the 59 admissible first primes p≥138,000. Two terminal methods agree on the 1,919,478 prefixes of four new primes, with zero ordered completions. The last two primes have no arbitrary size bound in this computation.

Run from this directory with Python 3.9 or later. The exact replay of the minimizing triple uses the standard library. The other commands use python-flint for primality or terminal factors.

    python -B with_seven_find_seed.py
    python -B -I with_seven_seed.py
    python -B with_seven_extend.py
    python -B with_seven_small_deficit.py
    python -B with_seven_six_tail.py
    g++ -O3 -std=c++17 with_seven_extend.cpp -lgmpxx -lgmp -o /tmp/erdos470-extend
    python -B with_seven_extend.py --rows | /tmp/erdos470-extend

Codex prepared these searches for Pascal Wallisch. The deficiency minimum identifies an actual partially constructed integer. A full prime extension is still needed to settle existence.
