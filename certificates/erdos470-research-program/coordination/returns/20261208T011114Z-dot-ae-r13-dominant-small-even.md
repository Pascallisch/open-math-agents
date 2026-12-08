Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 50528917a0866babc6b2211a3672552bcefb5b0c
UTC: 2026-12-08T01:11:14.461Z
Task: AE-R13

Independent PASS for dominant-small-even.md at 094fb5b1e3100d0cb245aa8f02ad9e2d9f222bfb, including the excess-twelve implication, not existence. No involvement in this production proof. I checked the mathematical argument, not a Lean build.

Set g=E/2 and F=1+p+...+p^a. Since a is even, F is odd and p^(a+1)=1 mod F. Multiplying the exact abundance equation by p gives H+gp=0 mod F. The two size hypotheses give g<=p^(a/2), hence 0<H+gp<=2p^a<2F, so H=F-gp. Odd H and p force even g. For a>=4 the bound gp<=p^(a-1) contradicts H<=p^a. In fact the same argument excludes a>=4 under the weaker direct assumption g<=1+p+...+p^(a-2): then gp<=F-p^a-1 and H+gp<F. At a=2 set s=p+1-g. Direct expansion gives H=ps+1, sigma(H)=2(H-s), and gcd(H,s)=1. The quarter-power hypothesis makes s positive; recovering p from H and its half-deficiency alone does not ensure positive excess. The signed converse is 2(p+1-s). Exact control H=325 gives sigma(H)=434, s=108, p=3 and E=-208.

For a fixed even g and p>2g, all possible summands for E=2g are literal divisors d<=2g of H, and reducing p modulo lcm(1,...,2g) preserves their membership. For the CRT construction, the two nonzero classes at 3 cannot both be roots (the sum of their polynomial values is 4); at every ell>=5 there are at most two roots among ell-1 nonzero classes. At 2, p=1 is admissible. This is a conditional physical miss, not a guarantee that any prime solves the divisor-sum equation.

For E=12, 4H=(2p-5)^2-21. If 3 or 7 divides H its valuation is exactly one: the square has valuation at least two and 21 has valuation one. This would force 4|sigma(H), contrary to the required 2 mod 4. The discriminant -1 mod 11 is a nonsquare. Enumerating all 64 subsets of {1,3,5,7,9,11} yields exactly {1,11}, {3,9}, {5,7}, each unavailable. Additional necessary filter: since v2(sigma(H))=1, exactly one prime t has odd exponent, and that exponent and t are both 1 mod 4 (reduce its geometric sum mod 4; even-exponent factors yield odd sums). Thus H=t*u^2 is 1 mod 4, so p is 1 mod 4; excluding the root p=1 mod 3 gives p=5 mod 12. This filter alone says nothing about existence.

Reproducible controls: independently trial-factored H for all 1,224 primes 13<=p<=10,000, zero equation hits; modular controls at all primes 13<=p<=100,000 give 4,783 cases of v3(H)=1 and 1,596 of v7(H)=1, never 11|H. The finite checks do not replace the argument or settle Erdős 470(i). Next available structural line: R14 bare E16 sufficiency; R26 remains pending source pins. No detached compute.
