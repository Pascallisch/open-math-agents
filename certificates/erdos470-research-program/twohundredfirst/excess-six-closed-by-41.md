# The sole-output-3 excess-six escape is impossible

**Theorem.** Every odd squarefree \(N\) with \(\sigma(N)\) supported on \(\{2,3\}\) and \(\sigma(N)-2N=6\) is semiperfect. In fact \(5\mid N\), and \(6=1+5\) is a sum of distinct proper divisors. No such squarefree \(N\) has excess \(30\). On the deficient side, a squarefree \(K\) with \(3\mid K\), \(5\nmid K\), and the same output support cannot have deficiency \(6\); the only such \(3\)-divisible \(K\) with deficiency \(30\) is \(51\). All statements are unrestricted in the number and size of the input primes.

Via the [previous exponent menu](../hundredninetysixth/single-odd-output.md), an odd weird number with sole odd output \(3\) is squarefree. Its divisors are also squarefree and inherit output support in \(\{2,3\}\). Thus the excess-six exception in the [previous nine-large-primes theorem](../twohundredth/sole-three-nine-large-primes.md) disappears. **Every odd weird number in this family would have a prime divisor greater than \(2.66\cdot10^{32}\) and would exceed \(5.68\cdot10^{97}\)**, as well as having at least 14 distinct prime divisors. This says nothing about candidates with other odd output primes.

## Finite forcing bounds, valid at every height

Since the input is squarefree, each prime factor \(p\) satisfies \(p+1=2^a3^b,\ a\ge1,\ b\ge0\). To upper-bound the index over any allowed set of such primes, retain all base-2 Fermat survivors in the rectangle \(a\le48,\ b\le32\), applying only the indicated omissions. This keeps every true prime, including 3, and any composite false positives only enlarge the bound. Outside the rectangle \(1/(2^a3^b-1)\le2/(2^a3^b)\); the nonnegative union of the two geometric tails is at most \(R=3(2^{-48}+3^{-33})\). Multiplying the product for finite survivors by \(1/(1-R)\) therefore covers all possible tail primes. The exact rational comparisons below do not rely on rounded decimals.

| Omitted inputs | Certified upper bound on the index |
|---|---:|
| 3 | \(187/100\) |
| 5 and 7 | \(91/50\) |
| 5 and 11 | \(19/10\) |
| 5 and 17 | \(49/25\) |
| 5 and 23 | \(397/200\) |
| 31 and every prime \(5\bmod8\) | \(197/100\) |

See the [standalone certificate](excess6-41-certificate.py) and the [independent replay](../literature/sole3-e6-independent.py), which uses a different rectangle and geometric tail for the key forcing bounds.

## The forbidden prime 41

For excess six, abundance forces \(3\mid N\). Write \(N=3U\). If \(5\mid N\), the theorem follows by complementation using \(6=1+5\). Otherwise abundance forces \(7,11,17\mid U\). The equation gives
\[
 U+1=2^\alpha3^\beta,\qquad \alpha,\beta\ge0,
\]
because \(\sigma(N)=6(U+1)\). At 7, \(2=3^2\bmod7\) and 3 has order 6, so \(\beta\) is even. At 11, \(3=2^8\bmod11\) and 2 has order 10, so \(\alpha\) is even. At 17, \(2=3^{14}\bmod17\) and 3 has order 16, so \(\beta\equiv2\alpha\bmod16\). In particular \(4\mid\beta\). Since \(5\nmid U\), the value \(2^\alpha3^\beta\) is not \(1\bmod5\), hence \(\alpha\equiv2\bmod4\). Thus for nonnegative \(i,j\),
\[
 U+1=4W^4,\quad W=2^i3^j,\qquad U=(2W^2-1)(2W^2+1).
\]
For a prime \(p\equiv5\bmod8\), the quadratic symbols \((2/p)=-1\) and \((-1/p)=1\) prevent either factor from vanishing modulo \(p\). The last abundance bound in the table consequently forces \(31\mid U\).

The three relevant congruences are
\[
 11\mid U\Longrightarrow 2i+j\equiv4\pmod5,\qquad
 31\mid U\Longrightarrow j\equiv i+3\pmod5,\qquad
 17\mid U\Longrightarrow j\equiv1+2i\pmod4 .
\]
The first follows from the discrete log at 11 above; the second projects \(4W^4\equiv1\bmod31\) to its order-five component (raise to the sixth power, then \(3^6\equiv2^4\bmod31\), and 2 has order 5). The third is \(\beta\equiv2\alpha\bmod16\). The first two force \(i\equiv2\bmod5\); the third makes \(j\) odd. But \(2^{10}=3^4=-1\bmod41\), so \(2^{4i+2}3^{4j}=1\bmod41\). This puts \(41\) in the squarefree \(U\), and \(42=\sigma(41)\) then puts \(7\) in \(\sigma(N)\), a contradiction. There is no exterior-rank cutoff and no bound on \(W\) in the argument.

## Signed shifts six and thirty

For \(K=3U\) with signed excess \(6d\), the same normalization gives \(U+d=2^\alpha3^\beta\). If the excess is \(30\), the prime \(5\) cannot divide \(K\) because \(5\mid30\) but \(5\nmid\sigma(K)\). Abundance forces \(3\mid K\) and then \(23\mid U\) by the 5,23-free bound. Now \(U+5=2^\alpha3^\beta\) is impossible modulo 23 because 2 and 3 are squares there and 5 is not. This is nonexistence of the squarefree number, not merely semiperfection.

For deficiency \(6\), let \(3\mid K,\ 5\nmid K\). If \(K>150\), its index \(2-6/K>49/25\) forces \(7,11,17\mid U\). But \(U-1=2^\alpha3^\beta\) at 7 and 11 makes both exponents odd, since \(-1\) has odd discrete logarithm in each relevant cyclic group. At 17 it instead gives \(\beta\equiv2\alpha+8\bmod16\), impossible. If \(K\le150\), squarefreeness permits only \(K=3\) or \(3p\) without 5, since \(3\cdot7\cdot11>150\). The two-prime deficiency is \(2p-4\), so deficiency 6 would require \(p=5\).

For deficiency \(30\), again 5 cannot divide \(K\). If \(K>750\), the index \(2-30/K>49/25\) forces 7 and 17 in \(U\). The value \(U-5=2^\alpha3^\beta\) is a square modulo 7, where it is \(2\), but is not a square modulo 17, where it is \(12\). The base 2 is a square and 3 a nonsquare in both groups, so the same \(\beta\) cannot do this. An independent finite prime-palette check up through 750 leaves exactly \(K=51\).

## More exterior primes if 5 is absent

At the first failed fold from the prior proof, let \(q\) be the failed prime after the deficient prefix \(K\). The preceding exact exclusions show at least seven exterior bases were already present and \(q>499K/1500\). If \(5\nmid N\), then \(5\nmid K\). The signed-shift exclusions above and \(\delta(K)\equiv6,30\bmod36\) force \(\delta(K)\ge42\). Using final abundance and the squarefree suffix,
\[
 \sum_{p\text{ in suffix starting at }q}\frac qp
 >\frac{\delta(K)q}{2K}>\frac{3493}{500}.
\]
Each term is at most one, so at least seven suffix primes are needed, in addition to the seven exterior bases already in \(K\). **Every five-free odd weird candidate with sole odd output \(3\) would therefore have at least 14 distinct prime factors exceeding 5,000 and at least 19 distinct prime factors in total.** If there are exactly seven suffix primes, their largest is less than \(500q/493\), and the residue restrictions imply \(\delta(K)=42\). This gives a prescribed density/deficit problem, not a proof about all later gaps.

## Uniform size strengthening

The exact starter profiles have \(\Delta=2\) whenever \(5\mid N\) (5 is already in \(H\)). In this case \(q>499K/1000\). There are at least two suffix primes because even the smallest possible \(\delta(K)=6\) gives \(\sum q/p>1497/1000\). If the prefix has \(\delta(K)\ge42\), the same argument gives at least eleven suffix primes. The excess-six exclusion does **not** exclude a deficient prefix with deficiency six when 5 is present.

Let \(K_0=55335\cdot6143\cdot6911\cdot8191\cdot8747\cdot13121\cdot15551\cdot23327\), the previous rigorous floor on the failure predecessor. With \(5\mid N\), \(N>K_0(499K_0/1000)^2>1.28\cdot10^{98}\). With \(5\nmid N\), the seven suffix primes give \(N>K_0(499K_0/1500)^7>7.65\cdot10^{259}\). These are exact integer-rational comparisons. **Any odd weird number in the sole-output-3 family exceeds \(1.28\cdot10^{98}\).**

Credit: Literature supplied the initial exact forcing argument and independently checked the new upper products; Existence found and independently checked the exponent couplings and confirmed that the finite height rejections were explained by the same global 41 obstruction; Nonexistence audited quartic shape, cyclic congruences and the signed-six boundary. The director derived the compact all-height 41 contradiction, the signed-thirty check and the later-suffix implication. The first-abundance specialist supplied the preceding branch reduction and independent neighboring-shape checks. Dot external review of this increment remains separate. Erdős 470(i) in full remains open.
