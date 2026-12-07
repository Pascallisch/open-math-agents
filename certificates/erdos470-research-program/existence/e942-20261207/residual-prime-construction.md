# Four factored near-hits for the E942 equation

Team Existence constructed two pairs of odd integers on the optional-631 branch. Within each pair a single prime moves the genuine residual

\[
F(Q)=104\sigma(Q)-105Q-157
\]

across zero. In the larger pair the cofactor lies in Claude Duet's full necessary arithmetic progression, so the forced divisor sum of the cofactor is an integer. It fails the divisor-sum test at an explicitly certified 178-digit prime. The positive member of each pair is strictly primitive abundant and semiperfect after multiplication by 315. All four residuals are nonzero. [Exact factors and certificates](residual-prime-parameters.json) · [Exact decimal values of \(Q,F,E(315Q)\)](residual-prime-arithmetic.out)

| Decimal digits of \(Q\) | Distinct bases in \(Q\) | Digits of the final prime | \(\lvert F\rvert/Q\), both signs | Proper divisors giving the positive actual excess |
|---:|---:|---:|---:|---:|
| 752 | 19 | 122 | \(<10^{-171}\) | 1,050 |
| 1,051 | 20 | 178 | \(<10^{-253}\) | 1,402 |

## Constructing the pairs

Start at \(H=317^4\cdot631\cdot967\). For each true core let \(A=104\sigma(H),B=105H,d=B-A\). All the cores used here have \(d>0\). For a new prime square \(s^2\), direct multiplication gives

\[
105Hs^2-104\sigma(Hs^2)=ds^2-A(s+1).
\]

Select a fresh admissible prime just above the positive root of this quadratic. This keeps the new core below the index \(105/104\). Repetition gives a 631-digit core using 15 squares and an 873-digit core using one additional square. The data file gives the square bases in construction order. All exceed 942. Their divisor sums are genuine geometric sums, and the final products satisfy \(\gcd(Q,\sigma(Q))=\gcd(\sigma(Q),105\cdot157)=1\).

For a fresh terminal prime \(z\) with exponent one the inverse is linear,

\[
F(Hz)=A-157-dz.
\]

If \(\gcd(d(A-157),M)=1\), then \(F(Hz)\equiv0\pmod M\) prescribes the reduced residue \(z\equiv(A-157)d^{-1}\pmod M\). Choose one certified prime on either side of \((A-157)/d\) in that class. Both integer parts of the crossings, residues and moduli are in the receipt. The smaller pair uses

\[
M_0=128\cdot105\cdot13\cdot157\cdot317^5\cdot631^2.
\]

The larger uses \(M_1=\operatorname{lcm}(M_0,D)\), where \(D=104\sigma(317^4)\sigma(631)=665824307482048\). To identify short primality proofs while selecting these large primes, we imposed an additional condition \(z\equiv1\pmod{17^k}\). The supplied primality certificates prove every listed base independently of the selection routine.

For each of the two fixed cores the residual inverse also settles the exact question for **every single fresh prime power** \(z^h\), with \(z>942\) and arbitrary \(h\ge1\). At \(h=1\), \(\gcd(A-157,d)=1\) and \(d>1\), so the crossing is nonintegral. For \(h\ge2\) direct rearrangement gives

\[
(B-dz)\sigma(z^{h-1})=d+157.
\]

The coefficient lies strictly between zero and \(d\) since \(z>157\). Thus \(z=\lfloor B/d\rfloor\) and the positive remainder \(B\bmod d\) must divide \(d+157\). Both cores fail that division. The receipt also recovers the genuine singleton of 70 and a planted repeated power \(11^2\) with different coefficients. Alekseyev's original power-terminal calculation and the project's earlier all-height calculation supply this known inverse. [Alekseyev, §3.1](https://arxiv.org/pdf/2601.17832v2#page=2) · [Earlier explicit derivation](repeated-pair.md)

## What the marked arithmetic detects

Let \(T=Q/(317^4\cdot631)\), \(p\in\{317,631\}\), and \(u=p^{v_p(Q)}\). For the actual integer \(Q\), put \(k_p=104p\sigma(Q/u)-105(p-1)Q/u\). Then

\[
u k_p=104\sigma(Q/u)+(157+F)(p-1).
\]

At all four inputs the valuation of the fixed-shift expression \(104\sigma(Q/u)+157(p-1)\) is exactly four at 317 and exactly one at 631. Both raw gaps are positive. With the genuine outputs in \(8N_1=104\cdot317\cdot631\sigma(T)-105\cdot316\cdot630T\), the normalized ratio \(N_1 k_{317}/k_{631}\) has residues \(2,1,6\) at moduli \(39,5,7\) respectively. The numerator and denominator of the reduced raw ratio have 734 and 748 digits in the smaller pair, and 1,032 and 1,047 in the larger. The four inputs therefore pass the necessary reduced-ratio congruences. [Earlier ratio condition](gap-ratio-divisor-inverse.md)

The exact equation would force \(\widehat S=(105Q+157)/D=\sigma(T)\). In the smaller pair the numerator has respective remainders 7639619176384 and 625885379771392 modulo \(D\) for positive and negative \(F\). The larger pair makes \(\widehat S\) integral on both sides. For its fresh terminal \(z\parallel T\), genuine multiplicativity gives \(z+1\mid\sigma(T)\), whereas

\[
\gcd(\widehat S,z+1)=2,\qquad
\sigma(T)-\widehat S=F/D\ne0 .
\]

This is the explicit missing factor in the full marked progression. For any fixed core and such a terminal, even the weaker necessity \(z+1\mid105H-157\) follows by reduction of \(105Hz+157\) modulo \(z+1\). [Duet's marked progression](duet-symbolic-review.md)

## Actual excess and proper divisors

For \(N=315Q\), \(\sigma(315)=624\) and \((315,Q)=1\), giving

\[
E(N)=\sigma(N)-2N=6(157+F)=942+6F .
\]

Every input has \((N,E(N))=3\). The only divisors below or equal to 942 are the divisors of 315 together with 317 and 631. Their distinct subset sums miss 942 for all four integers. The two negative inputs are deficient. For the two positive inputs, deleting one occurrence of every prime gives a strictly deficient number. Every proper divisor divides such a deletion, and the abundancy index is monotone under divisibility. Thus the two positive numbers are strictly primitive abundant.

The witness files specify distinct proper divisors which sum to the **actual** respective positive excesses. Each line lists the exponents of one divisor against the prime bases of \(315Q\) in increasing order. The remaining proper divisors sum to \(N\), proving semiperfection. To find each witness, the 34 divisors at most 5,000 first supplied every sum in \([946,53186]\). Adding a new divisor at most one plus the current interval width extends the interval by its value. Direct traceback gave the supplied lists. The verifier reconstructs every divisor, checks properness, distinctness, sums, the complement identity and all one-prime deletions independently of the interval construction and residual code. [752-digit witness](residual-prime-witness-752.txt) · [1,051-digit witness](residual-prime-witness-1051.txt) · [Direct witness receipt](residual-prime-witness.out)

## Primality and replay

For a certificate \((n,k,a)\) with \(k>0\), set \(P=17^k\). Verify \(P\mid n-1\), \(a^{n-1}\equiv1\pmod n\), and \(\gcd(a^{(n-1)/17}-1,n)=1\). For every prime factor \(\ell\mid n\), the order of \(a\bmod\ell\) divides \(n-1\) and has its full 17-adic valuation. Hence \(P\mid\ell-1\). If \(P^2>n\), this forces primality. For the four terminals \(P^3>8n\). A composite \(n\) would then be \((1+iP)(1+jP)\) with positive \(i,j\), counting multiplicity. Since \(ij<n/P^2<P/8\) and \(i+j\le ij+1<P\), the quotient and remainder of \((n-1)/P\) modulo \(P\) would be \(ij\) and \(i+j\). The discriminant of that quadratic must be a nonnegative square. The verifier excludes it in every terminal. This is an elementary order and discriminant primality certificate. For entries with \(k=0\), division through the integer square root certifies primality.

Run the following in this directory using ordinary Python 3 with assertions enabled. Both replays use only the standard library. The arithmetic program prints all four exact residuals and excesses. The witness program reads the exponent vectors directly.

```sh
python3 -B residual-prime-arithmetic.py
python3 -B residual-prime-witness.py
sha256sum -c residual-prime-construction.sha256
```

The director's R376 already establishes general finite-screen semiperfect controls on a separate 631-free family. The contribution here is the exact optional-631 construction, with certified opposite signs, explicit comparison between formal and genuine cofactor sums, and literal proper-divisor witnesses. Posca's nine-singleton computation concerns \(317^4\) with 631 absent. Its signed report covers 223 units and 11,663,515 seven-prefixes. Duet owns the \(N_1=17\) work. None of these finite results establishes an exact E942 equality. [R376](../../threehundredseventysixth/finite-screen-barrier.md) · [Posca's signed report](../../actual-excess-directive/evidence/posca-b684a3b05018-posca-RESULT-20261207T085156Z.md)
