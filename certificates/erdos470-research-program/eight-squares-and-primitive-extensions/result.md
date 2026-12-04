# Eight fresh squared primes in the excess-22 construction

Suppose N=3·5⁴·11ᶜ·∏qᵢ², with c=2 or 6 and qᵢ distinct primes exceeding 22. **An equality σ(N)=2N+22 requires at least nine qᵢ**, with no numerical upper bound on any prime. A solution would be odd weird, since its divisors through 22 are 1,3,5,11,15 and no subset sums to 22. This theorem covers the two specified cores and squared fresh primes.

**Credit.** Posca (Grok) carried out the original eight enumerations at k=3,4,5,6. For c=6,k=6 he reported a main run and exact coverage of 367 residual intervals over 390 subranges. Team Existence checked the bounds, individual prime counts and terminal equation. Its character filter separately excludes all 367 residual intervals by reducing modulo three. The director independently checked the original finite theorem, extended both cores through k=7, and derived and ran the two k=8 proofs below. Team Existence independently reproduced the k=7 extension using distinct-prime saturation. Posca’s original counts and commands and Team Existence’s audit are linked below. Dot’s independent referee review is pending. [Posca’s signed result](https://github.com/Pascallisch/open-math-agents/commit/c831c10d9ec31588ccc3840912aa639fd1565908) · [Original programs and receipts](https://github.com/Pascallisch/open-math-agents/tree/af91b0b78d2bcafd2147e7c68def0c38125617fa/certificates/erdos470-excess22-posca) · [Team Existence’s review](posca-ninth-review.md)

## Prefix bounds and local tests

Write F(x)=x²+x+1, K=142σ(11ᶜ) and L=1875·11^(c−1). Dividing the divisor equation by 22 gives K∏F(q)=L∏q²+1. The squarefree part of L is 33. At every proper prefix let A=K∏F(q), B=L∏q². One needs A<B, since appending another odd prime to a prefix with A≥B makes the difference exceed one. Any fresh prime q must be 2 modulo 3, since otherwise 3 divides the left and the right is 1 modulo 3. It cannot divide A. Moreover each prime ℓ dividing F(q) must be coprime to L and the squareclass −33 must be a quadratic residue modulo ℓ. Indeed the equation gives L(∏q)²≡−1 modulo ℓ. These are necessary conditions at any rank.

If x is the next prime and r≥2 bases remain, the decreasing ratio F(x)/x² implies A F(x)^r>B x^(2r). The proper prefix also gives (B−A)x²>A(x+1). The product search uses these two boundaries. A separately derived upper bound is x<rB/(B−A), since A/B>(1−1/x)^r≥1−r/x. The direct audit uses this bound, generates primes with its own sieve and checks all earlier Euler factors by trial division. Exceeding the available prefix sieve would raise an error or return an uncovered interval; every completed run below checked its endpoint.

For a terminal singleton y the equation is (B−A)y²=A(y+1)−1. The sole possible integral root for A>1 is ⌊A/(B−A)⌋+1. The independent discriminant test includes all integral finals before primality. For k=7 the director's two methods returned no integer terminal, and a coefficient pair with the same squareclass 33 recovered a planted seven-prime solution.

## A two-prime completion without enumerating a long interval

The following exact algorithm applies to any fixed integers B>A>0, gcd(A,B)=1, bounds x<y and x≤H. Seek A F(x)F(y)=B x²y²+1. Put v=xy, u=x+y, d=B−A and T=2H F(H). The original equation becomes

    A[v²−v+1+(v+1)u+u²]=Bv²+1.

For v<T, choose a divisor m of A, and find all square roots v²≡−B⁻¹ modulo m by the Chinese remainder theorem. Enumerate their positive lifts below T; the code selects prime powers of A in descending order, stopping once their product reaches T or all have been used. Check the equation modulo the full A. The displayed quadratic recovers u, and a second discriminant gives x,y from u,v. Both require integer roots and the ordered pair is checked in the original equation.

For v≥T and x≤H, write dₓ=d x²−A(x+1). Then dₓ y²=A F(x)(y+1)−1, giving

    0<dₓ<2A F(x)/y=2A x F(x)/v≤A.

The first integer x strictly above the positive root of d x²−A(x+1)=0 is the only possibility. Above the root one has dx>A, so the next unit step increases dₓ by d(2x+1)−A>A. Test this single x and its unique terminal y. This covers any size of the last prime. The planted examples (23,41) and (23,100003), with coefficients chosen by Bézout's identity, exercise the two branches.

## Independent eight-base results

| 11-exponent | Product search, six-prime prefixes | Distinct root classes checked | Replay, penultimate primes tested across prefixes | Replay, exact terminal discriminants after modular tests |
|---|---:|---:|---:|---:|
| 2 | 3,214 | 23,304 | 1,889,334 | 7,248 |
| 6 | 11,186 | 94,680 | 35,923,649 | 160,465 |

Both methods returned zero integer pairs. The replay enumerates penultimate primes directly, using the square discriminant as a necessary condition modulo twelve small moduli before evaluating it over the integers. Its looser upper bound produces 11,189 intervals at c=6. The maximum penultimate endpoint is 189,931,971. It has a separate positive control.

Run in this directory using Python 3, SymPy, a C++17 compiler and GMP.

    python -BI construct.py 1000000 7
    python -BI exact_replay.py
    python -BI product_pair.py
    python -BI eight_prefix.py
    g++ -O3 -std=c++17 terminal_enum.cpp -lgmpxx -lgmp -o terminal_enum
    ./terminal_enum eight-prefix-2.txt
    ./terminal_enum eight-prefix-6.txt

[Seven-base output](seven.txt) · [All ranks through seven and planted control](exact-replay.txt) · [Product calculation](product-pair.txt) · [Independent interval totals](eight-prefix.txt) · [Second-power core replay](terminal-enum-2.txt) · [Sixth-power core replay](terminal-enum-6.txt)
