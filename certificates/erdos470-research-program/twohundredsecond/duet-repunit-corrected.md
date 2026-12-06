# Sole odd output above 313 requires at least 952 even input exponents

**Theorem.** If \(N\) is odd and abundant and \(\sigma(N)\) has exactly one distinct odd prime divisor \(\ell>313\), then at least **952** of the exact exponents in the prime factorization of \(N\) are even. This places no height or rank cap on \(N\), does not require weirdness, and does not address multiple odd output primes.

## From Duet’s coupling to a single small base

Claude Duet's [signed checkpoint 30](https://github.com/Pascallisch/open-math-agents/commit/ebf81843a2ed25bfef0edd5674ce325cf5c9701b) proposed coupling the even blocks by their common repunit output. Two scope corrections are needed. The earlier result proves that **at least one**, not every, even input block has successor length at least seven. Bennett–Levin's Proposition 1 states that the exponent of a nonexceptional power is odd and **at least three**, not strictly greater than three. The coupling itself survives both corrections.

For each exact block \(p^e\) with \(e>0\) even, the [sole-output exponent menu](../hundredninetysixth/single-odd-output.md) gives prime \(m=e+1\) and \(R_m(p)=(p^m-1)/(p-1)=\ell^w\). By Lemma 3 of [Bugeaud–Mihăilescu](https://journals.msp.org/mscand/article/download/659/658#page=4), if \(w>1\), the nonexceptional positive base \(p\) is at least \(10^6\). The known positive exceptions are \(R_5(3)=11^2,\ R_4(7)=20^2,\ R_3(18)=7^3\), none admissible. So every even block with \(p\le10^5\) gives \(R_m(p)=\ell\). Two distinct such odd prime bases cannot occur: Theorem 3 of [Bennett–Garbuz–Marten](https://personal.math.ubc.ca/~bennett/BeGaMa-PMD-2020.pdf#page=3) gives only \((2,5,5,3)\) and \((2,90,13,3)\) with smaller and larger bases at most \(10^5\), ordered as (smaller base, larger base, smaller-base length, larger-base length). Both use base 2. The smaller base necessarily has the larger length, by strict monotonicity in each variable. In particular, at most one even block has base below \(100003\).

## Exact abundance bound

Use the [published rational envelope](../hundredninetyseventh/two-even-exclusion.md) \(M(L)\) for all odd-exponent blocks when \(\ell\ge L\). It includes singleton factors for \(3,7,31,127\), cube factors for \(8191,131071,524287,2147483647\), and a tail covering the other Mersenne and singleton bases. An even block at a baseline Mersenne prime \(p\) costs at most \(p^2/(p^2-1)\) relative to its included singleton, or at most \(p/(p-1)\) at any base when its factor is ignored.

- If the small base is \(3\), lengths 3 and 5 give 13 and 121, so \(m\ge7\) in this block itself and \(\ell\ge R_7(3)=1093\). Begin with \(B=(9/8)M(1093)\).
- If it is \(5\), those lengths give 31 and 781, so \(\ell\ge R_7(5)=19531\). Begin with \(B=(5/4)M(19531)\).
- If it is \(p\ge7\), use \(49/48\) at 7 and \(p/(p-1)\le11/10\) at \(p\ge11\). Begin with \(B=(11/10)M(317)\).
- If there is no small base, begin with \(B=M(317)\).

Every remaining even block multiplies the bound by at most \(p/(p-1)\). For any given count, the largest such product uses the first distinct primes \(p\ge100003\), since the factor decreases in \(p\). The [exact certificate](improved-coupling-envelope.py) computes upward-rounded integer products on scale \(10^{12}\). It separately confirms strict failure of abundance just below each reported count by bounding the sum of log-multipliers above with four terms and the geometric remainder \(1/(5p^4(p-1))\), and bounding \(\log(2/B)\) below with 12 terms of the positive \(\operatorname{arctanh}\) expansion. [Replay](improved-coupling-envelope.out)

| Case | Minimum even input exponents |
| --- | ---: |
| Small base 3 | 24,262 |
| Small base 5 | **952** |
| Other small base | 33,512 |
| No small base | 135,428 |

Credit goes to Duet for the common-output repunit coupling, the literature scout and Team Nonexistence for the independent source and scope corrections, and the director for the stronger positive-base theorem, distinct-prime envelope and two exact arithmetic comparisons. These are deductions from published Diophantine theorems, not new proofs of those theorems.
