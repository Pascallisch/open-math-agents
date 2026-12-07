# Odd output primes must come from multiple complete blocks

Suppose \(Q=317^e V\) satisfies the complete E942 equation and support, with no restriction on rank or heights. Set \(L=8295/8242\). The equation gives \(I(V)>L\) by saturating at 317. Count a complete block \(p^h\Vert V\) when its divisor sum contains an odd prime other than 79. The count refers to distinct input blocks; the odd output prime may repeat.

| Status of 631 | Necessary number of these blocks | At that minimum, largest counted base |
|---|---:|---:|
| Exact singleton | At least 5 | At most 2502 |
| Absent | At least 6 | At most 1040 |
| Height at least two | At least 6, including 631 | At most 2504 |

In the no-631 case with exactly six such blocks, **8191 and 10111 must each occur in \(V\) exactly once**, outside those six. Thus at a squarefree kernel missing either prime this case needs at least seven counted blocks. This theorem applies across unbounded rank and unbounded absolute size.

## Blocks whose output has no other odd prime

If an odd-height block has output supported on \(\{2,79\}\), its height is exactly one. Indeed if \(4\mid h+1\) then \(p^2+1\) divides the output, has two-adic valuation one, and has no factor 79 because 79 is 3 modulo 4. If an odd prime \(d\mid h+1\), both \(\Phi_d(p)\) and \(\Phi_{2d}(p)\) divide the sum, are odd and exceed one. Both would be powers of 79. The first implies \(p^d\equiv1\pmod{79}\); the second divides \(p^d+1\), impossible. Hence \(h=1\) and \(p=2^a79^b-1\), \(a\ge1,b\ge0\).

At even height the entire odd sum is \(79^k\). For each prime \(d\mid h+1\), \(\Phi_d(p)\) must be a positive power of 79. If \(p\equiv1\pmod{79}\) this forces \(d=79\), but then the standard geometric-sum valuation is one and \(\Phi_{79}(p)>79\). For instance expand at \(p=1+79t\) modulo \(79^2\). Otherwise the order of \(p\) modulo 79 must equal \(d\), so all prime divisors of \(h+1\) are the same, and \(d\) is 3 or 13. If \(d^2\mid h+1\), the additional factor \(\Phi_{d^2}(p)=\sum_{i=0}^{d-1}p^{di}\equiv d\pmod{79}\) does not divide a power of 79. Thus \(h=2\) or 12. This proof applies with any chosen odd output prime at even height, replacing 78 by that prime minus one.

For \(p=631\) specifically, \(p+1=8\cdot79\), while any positive even height gives an odd sum congruent to 1 modulo 79. Thus precisely height one has output supported on the stated two primes.

## A uniform reciprocal bound

Write \(\mu\) for the sum of \(1/p\) over the superset of all possible bases just described. For the odd-height candidates enumerate \(1\le a\le32,0\le b\le6\). Test primality up to \(10^{10}\), and include every bigger formal value as a safe upper estimate. The omitted sum is at most

\[
             2\cdot2^{-32}\frac{79}{78}+\frac{2}{78\cdot79^6}
\]

since \(1/(2^a79^b-1)\le2/(2^a79^b)\). For each even \(h\) and \(k\le6h\), the only possible base is \(\lfloor79^{k/h}\rfloor\), since \(p^h<\sigma(p^h)<(p+1)^h\). Exact integer roots and divisor sums return no eligible base in these two finite lists. For larger \(k\), \(p>79^{k/h}-1\), and grouping by \(t=\lfloor k/h\rfloor\ge6\) bounds both tails by \(2(2+12)79^{-6}\cdot79/78\). The certificate gives

\[
           \mu<1837/10^6,\qquad \mu-1/631<253/10^6.
\]

Every product of the actual indices from these blocks is at most \(1/(1-\mu)\), since \(\prod(1-1/p)\ge1-\sum1/p\). For a missing listed base subtract its own reciprocal. If 631 is a singleton, multiply the bound for all smooth-output blocks by the first four generic saturated factors at 947, 953, 967, 971. This is below \(L\). Without 631 even the first five generic saturated factors, through 977, are insufficient. With 631 at a higher height, use the bound with 631 removed and multiply by \(631/630\) and the first four generic factors; this too is below \(L\). The stated minimum-count upper endpoints follow by appending a final \(p/(p-1)\) to each of these three strict inequalities. If the no-631 minimum omits either 8191 or 10111 from the smooth-output blocks, subtract that reciprocal and use six generic saturated factors through 983. Both bounds fall below \(L\). The even-height computation already excludes those two small bases at even height, so both are exact singletons.

A separate elementary bound counts blocks supplying *any* odd prime. An output that is purely a power of two forces a singleton Mersenne prime. The proof is the preceding odd-height argument with no odd output available; even heights are impossible. Beyond 942 the prime exponent of a Mersenne prime is odd and at least thirteen, since \(2^{11}-1=23\cdot89\). The product of all such singleton indices is at most \(6144/6143\), using \(\sum_{j\ge13,\ j\text{ odd}}2^{-j}=1/6144\). Consequently at least six blocks of \(V\) supply an odd factor when 631 occurs, and at least seven without 631. The maxima for respectively five and six unrestricted contributing blocks are tested exactly in the same receipt.

Team Existence derived this fixed-output result for E942. The characterization of pure Mersenne outputs and the use of saturated Euler factors are elementary and have earlier project antecedents. The chosen handling of 79 comes from the genuine optional block \(631+1\) in the [R373 norm analysis](../../threehundredseventythird/e942-reverse-and-norm.md). All estimates use rational arithmetic or certified upper bounds. [Program](output-suppliers.py) · [Receipt](output-suppliers.out)
