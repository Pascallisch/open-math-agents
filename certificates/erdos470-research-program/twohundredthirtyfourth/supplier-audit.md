# Independent audit: BV closure for a fixed-progression first-crossing family

Fix an odd deficient H>1 and a fixed even M. Let I(H)=σ(H)/H and

    Dcrit=(2/I(H))^φ(M).

Assume Dcrit>2. For sufficiently large starting x, form the first abundant N=H∏p over successive primes p≡1 (mod M), starting at x. This audit assumes the previously established amplified proper-sum interval and tail-fusion result: for this family, any non-semiperfect crossing must have positive excess E=O_{H,M}(x⁴/log x). It does not claim an unrestricted odd-weird theorem.

Choose fixed 2<D<Dcrit and set Y=x^D. The reciprocal theorem for the fixed prime progression gives

    Σ_{x≤p≤Y, p≡1 (mod M)} 1/p → log D/φ(M).

The squared-reciprocal contribution tends to zero, so the index through the complete [x,Y] block tends to I(H)D^(1/φ(M))<2. Thus this whole block occurs before the first crossing.

Consider the distinct primes r≡1 (mod M) in [2x,3x]. There are ≫_M x/log x of them; for large x they are coprime to M. For each r, the CRT gives one reduced residue class modulo Mr satisfying

    q≡1 (mod M),     q≡−1 (mod r).

Let r be bad if this class contains no prime q in [Y/2,Y]. The Bombieri–Vinogradov theorem, applied at both Y and Y/2, gives for any fixed A>0 a constant B such that the sum over moduli q₀≤sqrt(Y/2)/log^B Y of the maximal reduced-class prime-count errors at those two endpoints is O_A(Y/log^A Y). Because D>2 and M is fixed, every distinct modulus Mr≤3Mx is inside that range for large x. A bad r contributes at least

    (li(Y)−li(Y/2))/φ(Mr) ≫_M Y/(x log Y)

to the sum of the two endpoint errors: φ(Mr)≤Mr≤3Mx. With A=4, the number of bad r is O_M(x/log³x), negligible compared with the eligible ≫_M x/log x primes. The same supplier q may serve several r; no distinctness of suppliers is needed. Also q>r,H for large x.

Every good r is a divisor of N and has a supplier q dividing N with r|(q+1)|σ(N). The distinct good r therefore have product

    K=∏ r = exp(Ω_M(x)),       K | gcd(N,σ(N)) | E.

Here E>0 because the first nondeficient crossing is abundant; the construction has at least two fresh singleton prime factors, so equality σ(N)=2N is excluded by 2-adic valuation. Hence E≥K, contradicting E=O_{H,M}(x⁴/log x). Therefore every sufficiently late crossing in this specific full-progression family is semiperfect.

For H=3,M=4, Dcrit=(3/2)²=9/4>2. For every fixed deficient H, sufficiently large even M also have Dcrit>2 because φ(M) tends to infinity. The proof does not address moduli failing Dcrit>2, arbitrary subsets of the progression, or arbitrary odd first crossings. The Bombieri–Vinogradov bound supplies an asymptotic existence result here, not an explicit numerical x₀.
