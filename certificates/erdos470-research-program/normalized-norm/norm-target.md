# An ideal-class obstruction at every odd squarefree excess greater than one

December 5, 2026. Write σ for the sum of positive divisors. An odd weird number is abundant and has no subset of distinct proper divisors summing to the number. Its excess is E = σ(N) − 2N.

**Theorem.** Fix an odd squarefree E > 1. For every odd weird number N of excess E, let g = gcd(N,E) and K = Q(√(−2E)). The prime ideals above the rational prime divisors of σ(N)/g, with their valuations and a choice of conjugate for each, must multiply to a specified nonprincipal class of order two. The class is the product of the ramified primes above the prime divisors of 2g. In particular, if H is the exponent of the 2-primary subgroup of the ideal class group of K, then σ(N)/g cannot be a perfect Hth power. All prime factors, exponents and sizes of N are unrestricted.

## Normalizing a sum before factorization

More generally, for any positive E and N satisfying σ(N) = 2N + E, take g₀ = gcd(2N,E) and write A = 2N/g₀ = uz² and B = E/g₀ = vs² with u,v squarefree. Then A and B are coprime. Put w = uv, M = A+B and K = Q(√(−w)). For p dividing u write Pₚ for the ramified prime above p. Let J be their product. Then J² = (u). In the following table, one prime ideal from each conjugate pair above the primes dividing T, raised to its full valuation in T, has product of class C.

| Condition | T | C |
|---|---:|---|
| M odd | M | [J] |
| M even and w ≡ 1 mod 4 | M/2 | [J P₂] |
| M even and w ≡ 3 mod 4 | M/4 | [J] |

Take α = uz + s√(−w), of norm uM. At any prime p dividing u the valuation of (α) at Pₚ is one by the norm and coprimality. An odd prime above ℓ dividing M cannot divide both α and its conjugate, since it would divide their sum and difference and gcd(M,uvzs) = 1. Thus ℓ splits and only one orientation occurs. For even M, u,v,z,s are odd. If w ≡ 1 mod 4 then M ≡ 2 mod 4, and the norm contributes one ramified factor at 2. If w ≡ 3 mod 4 instead use α/2, integral with norm uM/4. Its odd trace uz rules out any common factor with its conjugate above 2. This proves all three rows, including splitting at 2 when 2 divides T. The target equals its inverse.

In rows one and three J is principal if u = 1 or v = 1 (use √(−w) in the latter case). For u,v > 1, a generator of norm u would give ux²+vy² = 1 in the ordinary integral basis or ux²+vy² = 4 in the half-integral basis. Indeed, the rational coefficient in the numerator must be divisible by u by reduction modulo each prime dividing u. In the half-integral case u,v are distinct coprime odd squarefree numbers greater than one. Neither a single term nor their sum can represent four. In row two the corresponding norm equation is ux²+vy² = 2, soluble only for u=v=1. This is an application of classical form–ideal composition. See David A. Cox, *Primes of the Form x²+ny²*, Theorem 7.7(iii).

## The field for an odd excess

For odd N and odd E, σ(N) is odd, hence N is a square by prime factorization. Write E = t h², t squarefree, g = gcd(N,E), a = sf(g), where sf denotes the squarefree part. If a prime has odd valuation in g it attains its full valuation in E because its valuation in N is even. Thus a divides t and sf(E/g) = t/a. The normalized inputs have kernels u = 2a and v = t/a and the same field K = Q(√(−2t)) for every g. We are in the first row since σ(N)/g is odd.

For squarefree E > 1 one has a = g. If g = E, then E divides N. Equality N = E is impossible for a square N. The proper divisor E would represent the entire excess, and its complement among all proper divisors would sum to N. Therefore g < E, giving u,v > 1 and a nonprincipal target. Projecting the class identity onto the 2-primary part proves the power obstruction. It also requires at least one valuation-weighted class with nonzero projection. This implication concerns the normalized sum σ(N)/g; it does not impose an a priori size limit on N.

For E = 7, the forms of discriminant −56 give a cyclic class group of order four. For E = 31 the reduced forms of discriminant −248 have first coefficients 1, 2, 3, 3, 6, 6, 7, 7. The norm of 10+√(−62) is 2·3⁴, so the fourth power of one class above 3 is the nonprincipal ramified class above 2. The group is cyclic of order eight. Vandita Patel previously classified primitive solutions of 2z²+31=yᵐ for odd prime m or m=4 and used the ramified ideal factor in a generalized Lebesgue–Nagell equation. These examples illustrate the obstruction. [Patel, §7 and Lemma 3.1](https://arxiv.org/abs/1910.07453). Consequently σ(N) cannot be a fourth power at excess seven or an eighth power at excess 31.

## Fixing the orientation from the shape of the input

At E = 7 suppose N = Vx⁸ for a fixed odd square V = w₀². For a split prime ℓ dividing σ(N), the prime over ℓ occurring in 2w₀x⁴+√(−14) corresponds to a square root r of −14 modulo ℓ for which −r/(2w₀) is a fourth power. The denominators are invertible by the normalized coprimality above. The classes of order four correspond to the forms [3,±2,5], whose odd prime values are 3 or 5 modulo 8, by reduction modulo 8. At these primes −1 is not a fourth power, so at most one choice of r works. For classes of order one or two both orientations give the same class. After a consistent choice of the group generator, each possible output prime has a definite class contribution, and their valuation-weighted sum must equal 2 modulo 4. Inverting the generator does not change the criterion.

For V = 19¹⁶ the two prime factors of σ(V) give classes 3 and 1 after the fourth-power test. For V = 3²·277⁴ the two contributions are both 3. With free orientation both inputs allow totals 0 and 2. With the fourth-power condition their totals are 0 and 2, respectively. When the input and cofactor are coprime, new divisor-sum factors must supply the remaining total, including their contributions to primes already present. These computations concern prospective completions of two deficient inputs.

## Controls using actual odd abundant numbers

A 72-digit square with prime-power factorization 3¹²·5¹⁰·17⁶·293²·2309²·25997²·93407²·102101²·275183² is strictly primitive abundant. Its full divisor sum S splits at every odd output prime in Q(√(−14)), meets S ≡ 2N+7 mod 56, and lies in the required genus, but every signed product gives the principal class. Deleting one copy of any prime leaves a deficient integer, which implies deficiency for every proper divisor by monotonicity of σ(d)/d. The shipped certificate represents its true excess by 119 distinct proper divisors. A separate 54-digit control also meets the prospective twelfth-power condition at every output prime and fails the class test. The 54-digit control has abundant proper divisors.

Team Nonexistence constructed a second strictly primitive abundant control with 170 digits and squarefree kernel u=131071. For the target σ(N)=2N+2 with N=uz² the element (1+z√(−u))/2 would have norm σ(N)/8 and odd trace. Its primitive prime-ideal factors must therefore multiply to the principal class. The splitting field of X³+31X+21 over Q contains Q(√(−u)); the discriminant is −u. The polynomial is irreducible modulo 2. Squarefree discriminant gives transposition inertia at u, so its cyclic cubic extension of the quadratic field is everywhere unramified. The ideal-class map to its cyclic Galois group hence gives a necessary test. For this control all 31 odd primes of σ(N)/8 split completely in the cubic, while the unramified primes above 2 have nontrivial Frobenius and valuation 14. The signed product cannot be principal. It passes the ordinary quadratic splitting tests. A separate ramified congruence for the specified trace also rejects this particular example. The supplied divisor sum certifies its actual semiperfection with 302 distinct proper divisors.

## Replay and attribution

Run these commands from this directory with Python 3, SymPy and PARI/GP. Each saved transcript records the corresponding successful check.

    gp -fq forms.gp
    gp -fq scout-ideals.gp
    python square-controls.py
    python orient.py
    python prime-kernel-check.py
    python audit-packet.py
    python cf-independent.py

The director derived the normalized obstruction, the oriented test and the square controls. Team Nonexistence and the literature scout independently checked the ideal argument. The scout factored 979 actual elements. The director replayed all three cases on 6,087 ordered coprime inputs A,B ≤ 100. Team Nonexistence supplied the 170-digit cubic control. The director independently replayed its factorization and Frobenius computations and used Team Existence's constructive method to produce the additive certificates. Team Existence's independent constructive result and its exact replay appear in [the companion proof](two-prime-return.md). The original weird-number problem and the independent referee review remain open.
