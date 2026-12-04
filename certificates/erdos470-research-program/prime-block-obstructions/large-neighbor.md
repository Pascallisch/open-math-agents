# Two exact restrictions on large prime factors of N+1

Let N be odd, σ(N)=2N+2, M=N+1, and let r be an odd prime factor of M. These hypotheses alone would make N an odd weird number. The sum of the proper divisors is N+2, and the omitted sum 2 cannot be formed by distinct odd divisors. All restrictions below hold at every input rank and height.

* If 5r²>3M, then 5M=8r²−18r. In particular 40N+121=(8r−9)². The interval 3/5≤r²/M≤5/8 is impossible.
* If 2r²≤M<3r², then 3M=8r²−2r. In particular 24N+25=(8r−1)².
* If M<2r², put D=2r−M/r. Then (D+1)²−8(r−1) must be a square and D≥(3√(4r−3)−1)/2. Equality is exactly the quadratic case below. Every other possibility has D>2r^(3/4). Thus for large r there is a forbidden interval of width asymptotic to 3r^(3/2) just below 2r², independent of the input rank.

Team Nonexistence derived the block classification in the [source proof](output-neighbor-two.md). The director derived the two square tests and the discriminant and boundary. Both teams contributed to the further checks. Dot's independent review was requested separately.

## Proof

Choose a full prime power P=p^e of N supplying r in F=1+p+⋯+P. Put h=N/P. Multiplicativity gives F|2(h+p), K=2(h+p)/F, σ(h)=KP−2(p−1), M=F(KP/2−p+1). If e=1 then r|(p+1) and r|(h−1). Both quotients are positive even, giving M≥4r². If e≥3 is odd the block factorization gives 2r³<N as in the source proof, hence M>3r². We may take e even for every regime below 3r². Then F is odd, 4|K, and K≥8 if p=3. In fact at p=3, 3∤σ(h) forces h≡1 mod3 since h is coprime to 3. Hence K/2≡1 mod3, and 4|K.

Since 2P−p+1≥F, a proper prime factor r<F would give M≥F²≥9r². Thus F=r and ℓ=e+1 is an odd prime. For K≥12, M≥F(6P−p+1)>3F² since F≤3P/2 and p−1<P. At K=8, M=r(4P−p+1)>2r² because 2F≤3P and p−1<P. If p≥5 this is even greater than 3r², since F≤5P/4 and p−1≤4P/25. At K=4, p≥5, M=r(2P−p+1)<2r². These exhaust all possibilities.

In the interval 2r²≤M<3r² the sole remaining choice is K=8,p=3. Then P=(2r+1)/3, h=4r−3=6P−5 and σ(h)=8P−4. Substitution gives 3M=8r²−2r. Conversely if ℓ is an odd prime, P=3^(ℓ−1), r=(3P−1)/2 is prime and σ(6P−5)=8P−4, then σ(P(6P−5))=2P(6P−5)+2 by coprimality and multiplication. This gives a direct search on a single index. Team Nonexistence eliminated a full prime-index progression. Team Existence gave an inverse construction using a quadratic class group. [Proofs and arithmetic checks](cofactor-three.md)

Below 2r² the other choice K=4 gives pP=(p−1)r+1 and h=2r−p. Consequently D=p−1+2(r−1)/p. The two integer roots of X²−(D+1)X+2(r−1) are p and the even number 2(r−1)/p. Since r≥p²+p+1, we have p≤x=(√(4r−3)−1)/2, with equality precisely for e=2. The function t−1+2(r−1)/t decreases up to x, and at x it equals 3x+1. For e≥4, p<r^(1/4). Substitution at r^(1/4) gives D>2r^(3/4)+r^(1/4)−1−2r^(−1/4)>2r^(3/4), since r^(1/4)>p≥5.

If 5r²>3M, 5r>3(2P−p+1). At p≥11, F≤11P/10 and (p−1)/P≤10/121 give the opposite strict inequality. At p=7,e=2 the proposed F=57 is composite. For p=7,e≥4 use F≤7P/6 and (p−1)/P≤6/2401. Thus p=5, and substitution gives 5M=8r²−18r. This implies r²/M>5/8. Equality 5r²=3M would require r=3, M=15 and N even. The claimed interval follows.

## The p=5 possibility

Here σ(h)=4(5^(ℓ−1)−2), h=(5^ℓ−11)/2 and h≡1 mod4. Since v₂(σ(h))=2, no prime 3 mod4 can occur in h to an odd exponent. Indeed any such prime costs at least two powers of two in σ(h), and h≡1 mod4 would require another. Thus a=v₃(h) is positive and even. Every odd prime of σ(h) has 2 as a quadratic residue, hence is 1 or 7 mod8. For any prime L|a+1, Φ_L(3) divides σ(h), and its residue 2L−1 modulo 8 forces L≡1 mod4. Also 5 is impossible because Φ₅(3)=121. Consequently a≥12 and 5^ℓ≡11 mod 3^12. Lifting gives ℓ≡126161 mod 354294. If L divides a+1, every listed divisor q of Φ_L(3) must satisfy 5^(ℓ−1)≡2 mod q. Eighteen single moduli and three incompatible pairs eliminate all possible L<229. It follows that a≥228. The proof lead and the director checked the modular obstructions separately. The least positive ℓ satisfying 5^ℓ≡11 mod 3^228 is greater than 3·10^108. In this specific branch r>10^(2·10^108), since r≥5^(ℓ−1) and 5³>10².

The Python standard library suffices to replay both certificates.

    python p5_check.py
    python check_p5_neighbor_228.py

## The e=2 boundary

Here r=p²+p+1 must be prime, so p≡2 mod3. We have h=2p²+p+2≡3 mod9. If p≡1 mod4 then h≡1 mod4, and v₂(σ(h))=2 forces v₃(h) even by the same argument as above, impossible. Thus p≡11 mod12. Write h=3m. Then 3m=2p²+p+2 and 2σ(m)=2p²−p+1. The cofactor m is prime to 30 (the polynomial 2p²+p+2 vanishes mod5 only at p=1 mod5, in which case v₅(h)=1 and 3|σ(h), contradicting σ(h)=4p²−2(p−1) mod3). The two identities

    (4p+1)²=24m−15,       (4p−1)²=16σ(m)−7

force every prime q|m into the classes 1,2,4,8 mod15 by the discriminant −15, and all odd prime factors of σ(m) other than 7 into the classes 1,2,4 mod7 by the discriminant −7. Further 49∤σ(m). The second square would otherwise have 7-adic valuation one. These assertions use the fundamental discriminants −15 and −7 and quadratic reciprocity.

The [exact rational calculation](block_cost.py) gives m>10^311 and at least 36 distinct prime factors of m. Indeed the index I(m)=3(2p²−p+1)/(2(2p²+p+2)) increases for p≥11. The Euler product of the 12 smallest allowed primes is insufficient at p=11. The first 13 primes already have product >10^20, forcing p>10^10. Hence I(m)>1.499999, which exceeds the Euler product on the 35 smallest allowed primes. For each allowable q≤2000 let c(q) be the least q^b passing the necessary output tests for b≤6, or q^7 if none passes. Then q^v/(q−1)^v divided by c(q) can exceed 1 only on the 40 bases identified by the code, for v=9000. For q>2000 use c(q)=q and (2000/1999)^v≤2000. Thus I(m)^v≤m times the product of those 40 correction factors. The displayed size bound follows by integer cross multiplication.

    python block_cost.py 9000 311

The branch restrictions above provide witness tests. No solution to either cofactor equation has been established.
