# Three-free excess six: two-adic structure and local impostors

Let N be odd, 3∤N, and σ(N)=2N+6. Then gcd(N,σ(N))=1, every base p≡2 (mod 3) has even exponent, and N≡1 (mod 3). Every odd-exponent base is 1 modulo 3. No rank bound or primitivity is needed for these statements.

Write k for the number of odd-exponent bases. Since σ(N)=2(N+3), if N≡3 (mod 4) then v₂σ(N)=2. Each odd-exponent block contributes at least one factor 2. If k=2, both individual valuations are 1. The standard geometric-sum identity

    v₂(σ(p^a))=v₂(p+1)+v₂(a+1)−1       (a odd)                       (1)

would force both odd-exponent bases to be 1 mod 4, making N≡1 mod 4, contradiction. Hence k=1. Write the unique block p^a. Then p≡3 mod 4, and the value 2 in (1) forces p≡3 mod 8 and a≡1 mod 4. Every other block has even exponent and is 1 mod 8, so N≡3 mod 8. Combining p≡1 mod 3 and 3∤a+1 gives

    p≡19 (mod 24),    a≡1 or 9 (mod 12).                             (2)

There is also a parity constraint on the even-exponent blocks. Let u count bases q≡1 (mod 4) whose even exponent is 2 mod 4. Since σ(q^(2b))≡(−1)^b mod 4 for q≡1 mod 4 and is 1 mod 4 for q≡3 mod 4, while σ(N)/4=(N+3)/2≡3 mod 4, one has

    (σ(p^a)/4)(−1)^u ≡3 (mod 4).                                     (3)

More explicitly, the required parity of u is odd, even, even, odd for (p mod 16,a mod 8) equal to (3,1),(3,5),(11,1),(11,5), respectively. These constraints apply with any number of even-exponent bases, including the remaining ≥5-even-exponent branch.

For completeness, if the input has exactly one odd-exponent base p^a and N≡1 mod 4, then p≡1 mod 4. The same identity gives: p≡1 mod 8 forces a≡7 mod 16, whereas p≡5 mod 8 forces a≡15 mod 16. Thus in the one-odd-block branch p≡7 mod 8 is impossible; p≡3 mod 8 is precisely the N≡3 mod 4 case above.

A separate modulo-3 count works in every parity branch. Among bases p≡1 mod 3, the number with a≡1 or 4 mod 6 is odd. Indeed a≡2 mod 3 is forbidden, σ(p^a)≡−1 exactly in those two remaining residue classes, every p≡2 mod 3 has even a and contributes 1, and σ(N)≡2 mod 3.

## Arbitrarily precise primitive semiperfect countercontrols

These local restrictions cannot alone exclude the remaining branch, even with actual strict primitivity and an unbounded number of even exponents. For every m≥1 there are odd strictly primitive abundant semiperfect inputs N such that

* gcd(N,15)=gcd(N,σ(N))=1;
* N has exactly one odd-exponent base, 19 to exponent one, and arbitrarily many even-exponent bases;
* N≡3 mod 8 and E(N)≡6 modulo 16·3^m;
* E(N)≠6.

To construct a deficient fixed seed, choose a prime q satisfying q≡1 (mod 4), q≡1 (mod 19), and

    −18q²+20q+14 ≡0 (mod 3^m).                                        (4)

Modulo 3 the polynomial has root q=2 and derivative 2, so Hensel lifting produces a unit root modulo 3^m. CRT and Dirichlet give arbitrarily large prime q in the resulting reduced class. Put B=19q². Its excess is −18q²+20q+20, so (4) and q≡1 mod 4 give E(B)≡6 modulo 16·3^m. B is deficient for sufficiently large q. Also q∤σ(B)=20(q²+q+1), 19∤σ(B) because q≡1 mod 19, and 3,5∤B. Apply the established [fixed-seed even-power extension theorem](primitive-even-power-fixed-seed.md) with modulus 16·3^m and fresh exponent 2. It preserves B, σ(B), coprimality, strict primitivity and the congruence, supplies a semiperfect input with arbitrarily many fresh even bases, and allows all fresh bases above 5. Its exact excess cannot equal 6: in an odd 5-free number the only possible sum of distinct proper divisors equal to 6 would be 1+5, so an abundant excess-six number is weird, whereas these inputs are semiperfect.

For the concrete seed B=19·29²=15979, σ(B)=17420 and E(B)=−14538≡6 mod 144; it is deficient and coprime-index. It illustrates the modulus-144 condition, though the actual semiperfect controls follow from the cited extension theorem rather than this seed alone. No odd weird number or actual 3-free excess-six solution is asserted. `python -BI check-excess-six-three-free-two-adic.py` checks the valuation table, this seed, and the Hensel/CRT seed congruences at four sample precisions.
