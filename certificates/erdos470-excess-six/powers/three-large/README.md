# A fourth large prime in the repeated-power excess-six family

Suppose n=3ᵃm, a≥2, m is squarefree and coprime to 30, and σ(n)=2n+6. Then **at least four distinct prime factors of m exceed 97, and at least three exceed 211**. Both conclusions hold for every exponent a and every number of prime factors. An integer satisfying the equation in this family would be odd weird. [Three primes above 211 and why an example would suffice](../large-bases/README.md)

Suppose at most three primes of m exceed 97. The three-prime bound then forces exactly three, all at least 223. Write m=Brpq with 223≤r<p<q, and B a product of distinct primes from 7 through 97. An earlier proof gives at least ten prime factors of m. With exactly ten, its first primes are either 7,11,19 or 7,11,31 or 7,19,29,31. These are conditions on B since it has at least seven prime factors. [Ten prime factors](../nine/COMPLETE.md) · [Ten-prime prefixes](../ten/README.md) · [Cases containing seven](../ten/WITH-SEVEN.md)

Let V=σ(B). Every proper prefix h of a solution is deficient, since otherwise adjoining the final prime produces an excess of at least σ(h)>6. A nondeficient earlier prefix would make the final predecessor nondeficient by multiplicativity. Thus 13V<18B already at exponent two. Also gcd(B,V)=1 and 9 does not divide V, since gcd(n,σ(n))=3 and σ(n)≡6 modulo 9.

Use a uniform upper bound U<2 for the index of the deficient 3ᵃB. For 3V<4B take U=3V/(2B). For 3V>4B use the index at the largest X=3ᵃ satisfying X(3V−4B)<V. Equality cannot occur since 3 does not divide B. The three remaining primes require U(1+1/r)³>2, so r has a finite upper bound. Once r is fixed, apply the same index argument to Br to obtain an upper bound on p from U'(1+1/p)²>2. The power of three and the last prime can then be eliminated exactly. [Two-prime equation and exponent bounds](../large-bases/README.md)

The Python run enumerated ten possible B with the exact cubic bound. It tested 1,660,659 quotients for the last prime, each allowing all q>p. The separate C++ enumeration tested 303,563 penultimate primes after first fixing the exponent. It used the simpler inequalities (1+1/r)³≤1+4/r at r≥4 and (1+1/p)²≤1+3/p, together with an independent residue filter. Neither program produced an integral final prime. [Transcripts](results.txt)

For the C++ filter, let k denote the number of prime factors in m. Exactly one special prime P is 2 modulo 3, since the valuation of σ(m) at 3 is one. Since σ(3ᵃ)≡4 modulo 9 and σ(n)≡6 modulo 9, σ(m)≡6 modulo 9. Dividing by 3 gives ((P+1)/3)(−1)ᵏ⁻¹≡2 modulo 3. This forces P≡2 modulo 9 for even k and P≡5 modulo 9 for odd k. The program applies this test if B already contains P. This accounts for differing counts of small cores in the two runs.

Use Python 3.9 or later with assertions enabled, and a C++17 compiler with GMP and a 64-bit unsigned long. From this directory run

    python -BI three_large.py
    g++ -O3 -std=c++17 -Wall -Wextra -Werror three_large.cpp -lgmpxx -lgmp -o /tmp/erdos470-three-large
    /tmp/erdos470-three-large

Codex derived and independently checked this restriction for Pascal Wallisch. The original existence problem remains open.
