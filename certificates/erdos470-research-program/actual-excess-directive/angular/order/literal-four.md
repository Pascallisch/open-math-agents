# Four first-width triples at the actual excess with incomplete unit rows

Let a be 42, 482, 572 or 662. Set S=(2a(a+46)+1383)/3, A=(S+1)/2, u=3S−14, and T=(u−a)u(u+a+46). The three factors of T are distinct odd primes in all four cases. For **every odd K coprime to T with σ(K)/K=S/A**, KT is semiperfect. There is no hypothesis about intervals or progressions in the divisor sums of K.

Since S=2A−1 is coprime to A, write K=AD. Direct multiplication gives σ(KT)−2KT=D e with e=S+3409. D and S are odd, so σ(K) is odd, hence the odd K is a square. With h the product of the primes occurring to odd exponent in A, write D=hB². If c|B, every listed proper divisor z of Ahc²T lifts to the distinct proper divisor z(B/c)² of KT. Their sum is exactly De whenever the listed sum is ehc². Taking the complement gives KT.

The seven literal packets, with 162 terms in total, are in [literal-four.json](literal-four.json). [Independent integer replay](check-literal-four.py) checks distinctness, divisibility, properness, primality and the exact excess for each packet. [Output](literal-four.out)

| a | c from the arithmetic of the core | number of distinct terms |
| --- | --- | --- |
| 42 | 1 | 26 |
| 482 | 1 | 16 |
| 572 | 7, 3221, 121 respectively | 18, 30, 28 |
| 662 | 37, 47 respectively | 24, 20 |

For a=572, A=h=11·10733. If v₁₁(B)=0, then 11² exactly divides K and 7 divides σ(11²)=133. As σ(K)=ShB² and 7 is coprime to Sh, 7 divides B. At v₁₁(B)=1 use 3221|σ(11⁴)=16105 and gcd(3221,Sh)=1. All larger heights give 121|B. For a=662, A=h=47·3329. If 47 does not divide B then σ(47²)=2257 forces 37|B. Otherwise 47|B. This exhausts both branches for every possible height.

**A further congruence family.** With the same formulas for any a yielding the indicated distinct primes, 3e−u=10241. When 3|D, a representation of 10241 by distinct divisors of 3A gives a physical representation of De: use uD/3 and multiply each participating unit divisor by D/3. For u>3A these coins are disjoint and proper. If v₃(A) is odd and at least 3 and 11²|A, then 3|D since K is square, while 3⁴·11² divides 3A and
$$
 10241=11+33+99+297+9801 .
$$
For example a=1999602 yields the prime triple 7996998281959, 7997000281561, 7997002281209. The congruence class a≡1999602 mod 294030 preserves v₃(A)=3 and 11²|A via A=((a+23)²+164)/3. The assertion applies when the triple is prime and a compatible core exists. Infinitude of such triples is open. [Arithmetic control](check-fixed-offset.py)

The director constructed the seven packets, height splits and fixed-offset argument. Nonexistence I supplied the original triples, reproduced all seven literal certificates separately, and disclosed involvement in earlier partial certificates. Dot has received the seven packets for external review. The fixed-offset extension is separate from that audit.
