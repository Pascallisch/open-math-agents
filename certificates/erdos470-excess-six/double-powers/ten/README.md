# Ten ordinary primes cannot finish an excess-six solution with repeated 3 and 7

Let n=3ᵃ7ᵇm with a,b≥2, 3 dividing b+1, and m squarefree and coprime to 210. If σ(n)=2n+6, **m needs at least eleven distinct prime factors**. For b≡5 modulo 9 it needs at least twelve. All are 1 modulo 3 and at least 31. This would make a witness in the stated family divisible by at least thirteen distinct primes including 3 and 7. [Eight and nine primes, congruences and the two-power identity](../README.md)

It remains to exclude exactly ten primes after the parent result. In this case b≡5 modulo 9, so Y=7ᵇ starts at 7⁵ and grows by factors of 7⁹. Write X=3ᵃ. The earlier seven-prime upper bound U<2 applies before the last three primes. The eighth prime p must satisfy U(1+1/p)³>2. This gives p≤504. The second program uses the looser p≤671 from (1+1/p)³≤1+4/p for p≥4.

For any fixed prefix B of eight or nine ordinary primes put V=σ(B). The actual shorter number 3ᵃ7ᵇB must stay deficient since adjoining any remaining prime increases the index, and adjoining the last to a nondeficient predecessor gives excess larger than six. If 7V<8B use 7V/(4B)<2 to bound the index. Otherwise use the exponent diagonal from the parent proof to get a uniform upper bound u<2. Let I(h)=σ(h)/h. Increase j until I(3^j) I(7^max(5,j)) V/B≥2. A deficient prefix has a<j or b<max(5,j). For each fixed exponent in these finite ranges, the limiting index in the other exponent is different from two, and either that limit or the largest deficient power gives an upper bound. Only b≡5 modulo 9 needs to be tested. The maximum over these fixed choices covers every deficient prefix.

Use u(1+1/r)²>2 for the ninth prime r and u(1+1/q)>2 for the tenth prime q. The calculation gives r≤7,199 and q≤20,865,096. After the residue and coprimality tests 1,780,862 ten-prime sets have limiting index above two. For each full set the parent identity bounds Y and determines X by exact division. Across 5,838,404 quotients there was no integral X≥9.

## Independent calculation

The second program bounds r through a different division into fixed exponents using C=21V−24B and X<14V/C or Y<6V/C when C>0. At a nine-prime prefix it separates two cases.

* Where 7V<8B, q is bounded independently of both exponents. The program enumerates q and then the powers of three for each full prime set. The numerator of the quotient for Y must be divisible by 7⁵. Of 189,777 full sets in this case, 495 exponent quotients survived that congruence. None gave integral Y.
* Where 7V>8B, at least one exponent lies in the finite ranges just given. After fixing it, write h for the fixed numerical portion, s=σ(h), t for the other prime (3 or 7), Z for its power and D=ts−2(t−1)h. Multiplicativity gives

      (Dq+ts)(s−DZ) = (t−1)(2hs−6D).

  Both factors are positive. The first equals [s(q+1)+6(t−1)]/Z and the second follows from deficiency before adjoining q. Hence when D>0 use Z≤⌊(s−1)/D⌋. When D<0, bound s−DZ by the right-hand side, since the first factor is an integer at least one. The case D=0 is impossible since t does not divide 2(t−1)h. The quotient for q now tests every size of the last prime. Across 1,075 such prefixes this method tested 13,649 quotients with zero integral q above the preceding prime.

Together the two checks exclude exactly ten cofactor primes with no cutoff on either exponent or the integer size. The parity of the cofactor rank when b≡5 modulo 9 gives the twelve-prime lower bound in that case. [Exact transcripts](results.txt)

Run both standard-library programs from this directory with Python 3.9 or later and assertions enabled.

    python -BI test_last_prime.py
    python -BI test_prefix.py

Codex derived the two determinations of the final prime and checked the result for Pascal Wallisch. The full existence question remains open.
