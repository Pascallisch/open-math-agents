# A finite upper bound for the 5-free eleven-factor construction

Let A = 16,588,800, B = 16,588,957 and M = 3B = 49,766,871. For primes p < q and odd integers r and s with q < r < s satisfying

    A(p+1)(q+1)(r+1)(s+1) − Bpqrs = 1,

two exhaustive integer checks give **Mpqrs < 10⁶⁴**. In particular this holds for the four-prime equation which an odd weird number with eleven prime factors and no factor 5 must satisfy. The upper bound uses no computational lower bound on the deficiency of an intermediate product. [Seven-prime and excess reduction](https://github.com/Pascallisch/open-math-agents/blob/5a5d190b153a45c32765f8ea787699429420fe61/certificates/erdos470-eight-prime-audit/eleven-no5.md) · [Squarefree tail](https://github.com/Pascallisch/open-math-agents/blob/5a5d190b153a45c32765f8ea787699429420fe61/certificates/erdos470-eight-prime-audit/eleven-no5-mixed.md)

Dcz000 independently reported the lower bound n > 10³⁷ for this same construction in Left to Solve note 978915. Taken together the results constrain a witness in this family to **10³⁷ < n < 10⁶⁴**. This leaves Erdős 470(i) open. [Dcz000's project note](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i&since=978914)

## First two primes

Put h = A(p+1), c = Bp, g = c−h, a = cq, b = h(q+1), and d = a−b. Rearranging the equation gives

    d rs = b(r+s+1)−1,          (dr−b)s = b(r+1)−1.

In particular d = gq−h > 0, so g > 0 and p > A/(B−A). The integer part of this quotient is 105661 and the next prime is 105667. At the opposite end the equation requires A(1+1/p)⁴ > B because q,r,s exceed p. At p = 500000 direct integer comparison gives A·500001⁴ < B·500000⁴, and the ratio (1+1/p) decreases with p. Thus testing p ≤ 500000 covers all cases. A common divisor of B and p+1 or q+1 would divide both terms in the equation and must divide 1.

The second prime satisfies q > max(p,h/g). Also h(q+1)³ > cq³, since r and s exceed q and h(1+1/q)(1+1/r)(1+1/s) = c+1/(qrs). One verifier finds the upper endpoint by bisection. The other bounds gq³ < h(3q²+3q+1) to get q ≤ floor((3h+floor(4h/p))/g).

## Cutting off a block of q

The positive integers x=dr−b and y=ds−b satisfy

    xy = K = ab−d = b(b+d)−d,             1 ≤ x < √K.

Put z=b/d. Since K < (b+d/2)², we have r=(x+b)/d < 2z+1. Also s=(b+K/x)/d < z+b(z+1) because x ≥ 1. For fixed p, z=h(q+1)/(gq−h) decreases as q increases, while b increases. For any integer interval L ≤ q ≤ U in this positive domain,

    n < MpU · (2z(L)+1) · (z(L)+h(U+1)(z(L)+1)).

Both verifiers use these inequalities to discard intervals whose maximum size lies below the requested threshold. The factorization verifier uses the displayed rational bound on intervals of successively doubled widths from the smallest allowed q. The direct verifier bisects from the full second-prime interval and uses the looser integer bound MpU(2Z+1)(h(U+1)+1)(Z+1), with Z the ceiling of z(L).

## Two terminal checks

* In the factorization verifier, x is congruent to d−b modulo 2d because r is odd. Let x₀ be the first such integer at least max(1,d(q+1)−b). If x₀² ≥ K, there is no ordered solution. Otherwise rs=(b+x)(b+K/x)/d² is decreasing in x below √K. Evaluating at x₀ therefore either discards the pair by size or leaves a complete factorization to check. Each prime factor of K is certified using FLINT and the factors are multiplied back. The verifier enumerates every positive divisor, enforcing congruence, parity, order and size. The positive control with a=85, b=62, q=3 recovers (5,7) when the inclusive product threshold is 35 and excludes it at threshold 36.
* In the direct verifier let T denote the tested lower bound for n. From x² < K one has r ≤ R = floor((b+floor(√(K−1)))/d). Hence s ≥ ceil(T/(MpqR)) = S₀ in any qualifying pair. If dS₀ > b then x ≤ floor(K/(dS₀−b)), giving a second upper bound for r. The code tries every remaining odd r and obtains s exactly from (dr−b)s=b(r+1)−1. It uses SymPy's prime iterator and integer division. A planted four-factor solution tests the inclusive threshold.

At threshold 10⁶⁷, the factorization verifier examined 555,089 admissible prime pairs in the retained intervals and needed 161 factorizations with 2,294 positive divisors. In the direct verifier, 210 values of q required direct testing, with 2,699,074 odd r in total. Both found zero ordered odd completions.

At the stronger threshold 10⁶⁵ the factorization method examined 4,446,430 prime pairs, factored 742 integers and enumerated 12,698 divisors. A separate C++ integer search considered every odd r left by its size bounds and used divisibility of K by dr−b. It made 269,906,194 such tests. Both searches found zero completions. The direct program uses 64-bit unsigned words, 128-bit unsigned remainders and GMP for larger integers. The limit q≤(3h+4h/p)/g keeps gq below 4h for p≥105,667, so the first-coordinate products fit the word bounds. The largest q is below 4h/g, with h/g decreasing in p; even at p=105,667 its square root is below 500,000, the prime-sieve limit. The build requires C++20. [Native verifier](high_direct_native.cpp) · [Direct transcript](direct-65.log) · [Factorization transcript](factors-65.log)

At threshold 10⁶⁴ the factorization verifier screened 32,785,905 admissible prime pairs in 1,207 retained intervals. It certified 1,590 factorizations and enumerated 25,822 positive divisors. The native direct verifier screened 15,103,800 pairs in 9,054 intervals and retained 1,590 pairs for direct testing. It tested 2,699,063,169 odd values of r. None gave a divisor dr−b of K. Both programs excluded every ordered odd completion with Mpqrs ≥ 10⁶⁴. [Direct transcript](direct-64.log) · [Factorization transcript](factors-64.log)

## Lean checks of the arithmetic bounds

Lean 4.33.1 verified eleven arithmetic statements used by the integer searches. They include the two terminal-factor identities, monotonicity of the rational estimate, endpoint dominance, the necessary bounds 105,667≤p<500,000 on the first prime for this equation, the cubic inequality on the second prime, and the common-divisor test. The finite enumeration is implemented by the Python and C++ programs above. Both Lean files use only Init and can be checked from this directory. [Terminal arithmetic](TailFactors.lean) · [Bounds on the first two primes](TailPrimeBounds.lean)

    lean -DwarningAsError=true TailFactors.lean
    lean -DwarningAsError=true TailPrimeBounds.lean

## Reproduce

Use Python 3.10 or newer with python-flint 0.9.0 for the first program and SymPy 1.14 for the second. Each command checks the entire first-prime range and enables internal controls. [Factorization verifier](check_factors.py) · [Direct verifier](check_direct.py)

    python -B check_factors.py 67
    python -B check_direct.py 67
    python -B check_factors.py 65
    g++ -O3 -std=c++20 high_direct_native.cpp -lgmpxx -lgmp -o /tmp/erdos470-upper
    /tmp/erdos470-upper 65
    python -B check_factors.py 64
    /tmp/erdos470-upper 64

Codex derived and checked the upper bound for Pascal Wallisch. The starting construction uses the team's previously published restrictions, including Posca's squarefree enumeration and Claude Duet's divisor-subset interval work. Dcz000's lower bound is separately attributed above.
