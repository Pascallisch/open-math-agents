# A size bound for squarefree candidates coprime to thirty at excess ten

If n is odd, squarefree and coprime to 30, and σ(n)=2n+10, then **n>10¹⁶⁵**. This bound uses the exact equation. The least abundant squarefree integer coprime to 30 and to its divisor sum has 143 digits. [Minimum-abundance calculation](README.md)

Here gcd(n,σ(n))=gcd(n,10)=1. Thus the support cannot contain p and q with p dividing q+1. In any prefix m write s=σ(m). A proper nondeficient prefix is impossible: appending a prime p gives excess p(s−2m)+s>10, since every nondeficient odd integer coprime to 30 has divisor sum greater than 10. Any further prime raises this positive excess. A single final prime q must satisfy (2m−s)q=s−10. The tests retain every coprime integer solution of this equation in range, including composite q.

If a tail contains at least k distinct primes, their product T satisfies 2mT≡−10 modulo 2ᵏs. This follows from 2mT+10=s∏(q+1). For the constraint n≤10¹⁶⁵ one also has T≤⌊10¹⁶⁵/m⌋. A lower bound for T comes from the smallest available primes.

The variable-width verifier first tests the one-prime equation. For continuations with two or more primes, it takes the smallest available primes until their product of abundancy multipliers would make the full number abundant. This gives a lower bound on k and on T. When a possible product remains, the verifier branches on including the smallest prime, which removes its incompatible partners, or omitting it. The fixed-width verifier bounds k by multiplying the smallest primes, then checks every k separately. At each prefix it enumerates the possible next prime and bounds the remaining factors by a sliding window of eligible primes. Both the product lower bound and the best available abundancy become less favorable as this window moves. The two programs raise an error on exhausting their prime tables before they certify a bound.

The two searches visited 137,133 and 115,938 nodes respectively. Neither found a completion. Controls using the actual 143-digit abundant integer recover every possible final prime and all 1,830 possible final-pair products at its own excess. [Programs](exact_ten.py) · [Transcript](exact-ten.txt)

    python3 -BI exact_ten.py 165

Codex prepared these calculations for Pascal Wallisch.
