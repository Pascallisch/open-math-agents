# Excluding fourteen cofactor primes at excess ten

Let n=5ᵃm be odd, with a≥2, m squarefree and gcd(m,15)=1. An odd weird number in this family with σ(n)=2n+10 requires **at least fifteen distinct primes in m**, hence at least sixteen distinct primes in n and at least seventeen prime factors counted with multiplicity. The earlier certificate covers m with zero through thirteen prime factors. The two calculations below exclude exactly fourteen. [Earlier reductions and search](README.md)

Both calculations use X=5ᵃ and the exact equation X(5σ(m)−8m)=σ(m)+40. Any proper prefix Xh must be deficient while another prime remains. Put s=σ(h) and d=8h−5s. If d<0, prefix deficiency gives X<s/(−d). If d>0 with only two primes p<q still to choose, the necessary limiting abundancy implies dp²<10sp+5s. Put P=⌊(5s+√(25s²+5sd))/d⌋ and H=s(P+1). Then p≤P. When hp already has limiting abundancy above 8/5, its deficiency bounds X≤H. Otherwise q<5H and the full equation gives X≤H(5H+1)+40. The integer 8h−5s cannot vanish because 5∤h.

## Support search with separate bounds on each prefix

The first calculation chooses prime factors of m without fixing a until the prefix either crosses 8/5 or has only two remaining primes. Within that prefix it tests all powers of 5 from 25 up to the applicable bound. With r≥2 remaining factors, a fixed prefix v of divisor sum S and deficit D=2v−S requires its next prime to exceed S/D because the extended proper prefix must still be deficient. With two factors remaining, the equation becomes Dpq=S(p+q+1)−10. The calculation searches a short interval of p by division and then the allowed residue class for p+q by exact quadratic discriminants. It tested 1,265,454 fixed-power two-prime states. The 1,225,643 nonempty integer intervals contained no solution. [Program](free_tail.py) · [Transcript](support-fourteen.txt)

## Fixed exponents and projection onto the product

The second calculation bounds X over the entire support tree first. The derived bound is less than 5⁸⁷, so it tests all exponents from 2 through 86. For a fixed prefix v of divisor sum S, every one of the r remaining primes p must satisfy gcd(2vp,2ʳ⁻¹S(p+1))∣10. Let t₁<⋯<tᵣ be the r smallest eligible primes above the necessary lower cutoff and let T denote the product of the actual remaining primes. Let K be the product of the first r−1 minima, and let J be the product of their successors.

For fixed product T, the product of successors of the remaining primes is at most J(T/K+1). To see this, successively reduce each of the r−1 smaller factors to its corresponding minimum and increase the largest factor to preserve T. Replacing x≤y by x′≤x and y′=xy/x′ increases x′+y′, so it increases (x′+1)(y′+1). The comparison permits intermediate rational factors. Thus 2vT+10≤SJ(T/K+1). Whenever 2vK−SJ>0 the integer T lies between the product of the r minima and K(SJ−10)/(2vK−SJ). Also 2vT≡−10 modulo 2ʳS. The interval and congruence together close 26,992 prefixes.

For the final pair, this calculation projects onto pq and uses the discriminant of the resulting quadratic. If the raw product interval and the remaining p interval are both large, put g=gcd(S,D), A=S/g, B=D/g, e=10/g. The exact identity (Bp−A)(Bq−A)=A(A+B)−Be allows a finite divisor enumeration. The single use of this fallback required a prime factorization. The program proves primality of every factor using FLINT and multiplies the factors back to the integer before enumerating divisors. The complete search visited 1,459,646 states and found zero integral completions. [Program](product_tail.py) · [Transcript](product-fourteen.txt)

A third calculation independently excludes all fourteen-prime supports. It bounds the exponent by 11 via a congruence on a shifted cofactor. Its standalone check tested all powers allowed by the prefix bounds, and a separate fixed-power replay covered exponents 2 through 11. [Independent congruence proof, controls and Lean checks](independent/SHIFTED-CRT.md)

## Reproduction

Use Python with assertions enabled. The product verifier and the shared controls use python-flint 0.9.0. The controls plant 124 exact equations, check the sum and factored forms recover the supplied primes, and verify the pair recovered by the product method directly in the original equation.

    python3 -BI free_tail.py 14
    python3 -BI product_tail.py 14
    python3 -BI tail_controls.py

Codex prepared and checked these calculations for Pascal Wallisch. The exponent and prime factors of an actual solution are unrestricted in both exclusions.
