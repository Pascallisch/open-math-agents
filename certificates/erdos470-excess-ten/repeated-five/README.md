# Excess ten with a repeated five and a squarefree cofactor

Let n=5ᵃm be odd, with a≥2, m squarefree and gcd(m,15)=1. If σ(n)=2n+10, then **m has at least fifteen distinct prime factors**. Two further calculations exclude fourteen cofactor primes. [Fourteen-prime proof and both replays](FOURTEEN.md) The exponent a and the final primes have no size cutoff. Every solution in this family would be an odd weird number. The proper divisors sum to n+10, and the only partitions of 10 into distinct odd positive integers are 1+9 and 3+7. Neither is available when 3 is absent.

Put X=5ᵃ. Multiplicativity gives X(5σ(m)−8m)=σ(m)+40, so σ(m)/m>8/5. Also gcd(n,σ(n))=5. The cofactor is therefore coprime to σ(m), and 25∤σ(m). A proper prefix v=Xh with at least one cofactor prime still to be appended is deficient. Indeed σ(v)≥31, and adjoining a fresh prime q to a nondeficient v gives excess q(σ(v)−2v)+σ(v)>10. Any later cofactor extension increases that positive excess. For m=1 the power of 5 is deficient.

## Excluding each exponent

The first program obtains a finite common bound on X for every cofactor size k. At a partial cofactor h write s=σ(h) and d=8h−5s. Equality d=0 is impossible because 5∤h. If d<0, deficiency of Xh gives X<s/(−d). If d>0 and r primes remain, their least prime p satisfies 5s(p+1)ʳ>8hpʳ because the final cofactor must cross abundancy 8/5. This bounds p when branching. With one prime left, dp<5s and X≤s(p+1)+40 since 5σ(m)−8m is a positive integer.

With two primes p<q remaining and d>0, let P be the integer part of (5s+√(25s²+5sd))/d. The quadratic abundance inequality gives p≤P. Set H=s(P+1). If hp crosses 8/5, its proper-prefix deficiency gives X≤H. Otherwise the positive integer 8hp−5σ(hp) bounds q by 5H. Hence X≤H(5H+1)+40. For k=13, the bound from the full tree is below 5⁶⁴. The program checks all exponents 2 through 63 in this case.

At fixed X, a prefix v with divisor sum S and r remaining primes has positive deficit D=2v−S. Each candidate for the next prime p exceeds S/D while r≥2, by the deficiency of vp. The final equation shows that gcd(2vp,2ʳ⁻¹S(p+1)) must divide 10. The verifier bounds abundancy with the r smallest possible distinct primes that pass this gcd test, and then covers every eligible branch. A final prime is forced by Dp=S−10. For two final primes p<q, Dpq=S(p+q+1)−10. Their product falls in a single residue class given by 2v·pq≡−10 modulo 4S. The program uses the product interval and exact quadratic discriminants, or direct division near the smallest possible p. The product p(S(p+1)−10)/(Dp−S) decreases up to p=q, as follows from (Dp−S)(Dq−S)=S(S+D)−10D.

## Independent calculation

The second program searches prime supports before it determines a. It recovers X directly by integer division and switches to a finite exponent range when a proper prefix exceeds 8/5. Its independent final-prime and final-pair checks passed 376 constructed positive equations. For k=13 it visited 769,724 support prefixes, including 740,897 completed supports above 8/5 and 10,272 partial supports above 8/5. No solution survived. [Support-first proof, program and transcripts](independent/README.md)

    python3 -BI fixed.py 1 2 3 4 5 6 7 8 9 10 11 12 13

[Fixed-exponent program](fixed.py) · [Output by cofactor size](fixed.txt)

Codex prepared the two calculations for Pascal Wallisch.
