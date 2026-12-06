# Exact local divisor-sum valuation spectra for arbitrary prime-power profiles

Fix a prime \(\ell\), \(M\ge1\) for odd \(\ell\) and \(M\ge3\) for \(\ell=2\). Let \(R=\prod_{i=1}^n q_i^{e_i}\) for distinct prime bases different from \(\ell\), and positive fixed heights \(e_i\). Prescribe each base's class \(u_i\bmod\ell\) if \(\ell\) is odd, or its sign \(\varepsilon_i\bmod4\) at 2. All prescribed classes are units. The problem is to characterize simultaneously
\[
 R\equiv A\pmod{\ell^M},\qquad
 f_i=\min\big(M,v_\ell(\sigma(q_i^{e_i}))\big).
\]
There is an exact elementary test in an additive group of order \(\ell^{M-1}\) or \(2^{M-2}\), independent of the number of blocks. It also gives a polynomial-in-\(M\), polynomial-in-rank test if only the total capped output valuation is specified. **It does not determine the unit part of the output or solve an exact integer excess equation.**

## 1. Reduce each prime block to a ball or a shell

Put \(I=M-1\) for odd \(\ell\), and \(I=M-2\) at 2. For a prescribed class write each base uniquely as \(q_i\equiv \omega_i g^{x_i}\pmod{\ell^M}\), with \(x_i\in\mathbb Z/\ell^I\mathbb Z\). At odd \(\ell\), \(\omega_i\) is the unique \((\ell-1)\)-st root of unity lifting \(u_i\), and \(g=1+\ell\). At 2, \(\omega_i=\varepsilon_i=\pm1\) and \(g=5\). The two unit group decompositions follow by LTE and the unique unit root lift (or disjoint cosets modulo 4 at 2).

Let \(L_i=e_i+1\). At odd \(\ell\), let \(d_i\) be the order of its prescribed class modulo \(\ell\).

- If \(d_i=1\), the uncapped output valuation is \(v_\ell(L_i)\), independent of \(x_i\).
- If \(d_i\nmid L_i\), the output valuation is zero.
- If \(d_i>1\) and \(d_i\mid L_i\), the capped valuation is \(\min(M,C_i+v_\ell(x_i))\) with \(C_i=1+v_\ell(L_i)\).

For the last assertion, \(q_i-1\) is a unit, and \(v_\ell(q_i^{L_i}-1)=v_\ell(q_i^{d_i}-1)+v_\ell(L_i)\). Because \(q_i^{d_i}\equiv g^{d_i x_i}\) modulo the modulus and \(d_i\) is prime to \(\ell\), the first valuation is \(1+v_\ell(x_i)\) to the required precision. At \(x_i=0\) this always gives the capped value \(M\).

At 2, even \(e_i\) gives \(f_i=0\) regardless of sign. If \(e_i\) is odd and the sign is positive, \(f_i=\min(M,v_2(L_i))\). If \(e_i\) is odd and the sign is negative, the same variable formula holds with \(C_i=1+v_2(L_i)\). This is \(v_2(q_i+1)+v_2(L_i)-1\) from LTE, using \(q_i+1\equiv 1-5^{x_i}\); its valuation is \(2+v_2(x_i)\) up to the cap. Here \(C_i\ge2\), so the formula again gives \(M\) at \(x_i=0\).

Define \(B_h=\ell^h\mathbb Z/\ell^I\mathbb Z\) for \(0\le h\le I\), including \(B_I=\{0\}\), and \(S_h=B_h\setminus B_{h+1}\) for \(h<I\). For every constant block, only its prescribed value of \(f_i\) is allowed and every \(x_i\) is available. For every variable block, a prescription \(f_i<M\) requires \(f_i\ge C_i\) and \(x_i\in S_{f_i-C_i}\); \(f_i=M\) gives \(B_{\max(0,M-C_i)}\). These bounds never require a shell at \(I\). Multiplication by \(e_i\) shifts the level by \(v_\ell(e_i)\) and caps at \(I\), turning any shell mapped to level \(I\) into \(B_I\).

## 2. Sum the constraints exactly

First require the tame part of \(A\) to be \(\prod_i \omega_i^{e_i}\). Its principal exponent \(X\) must be in the exact sum of the contribution sets \(e_i x_i\) obtained above. Let \(h\) be the smallest level among those sets.

- If at least one contribution at level \(h\) is \(B_h\), the sum is \(B_h\).
- If only shells attain \(h\) and \(\ell\) is odd, one such shell gives \(S_h\), and at least two give \(B_h\).
- If only shells attain \(h\) and \(\ell=2\), the sum is \(S_h\) or \(B_{h+1}\) according as there are oddly or evenly many such shells.

Indeed all higher-level sets are inside \(B_{h+1}\). A minimal ball absorbs any allowed higher-level translation. A minimal shell contains every lift of its nonzero residual class at depth \(h+1\). At odd \(\ell\) any residue can be split into two nonzero residues modulo \(\ell\), and at 2 all nonzero residual digits are one. These give the claimed sets in both directions, regardless of the higher-level sets. The statement includes the all-zero case \(h=I\).

This proves necessity and sufficiency: every compatible tuple of residues for the individual bases lifts to distinct primes above any finite floor by Dirichlet's theorem. One can impose the tests simultaneously at any collection of distinct primes \(\ell\), by forming CRT classes **separately for each labelled input base** and then choosing fresh primes. The assigned heights remain fixed. There is no claim of abundance for this fixed-rank simultaneous realization.

If only \(f=\min(M,v_\ell(\sigma(R)))\) is prescribed, run a finite dynamic program. Keep the capped partial sum of all \(f_i\) and the ball or shell produced so far, beginning at \((0,B_I)\). At each block try its allowed \(f_i\)'s and use the two-set addition rule. There are at most \((M+1)(2I+1)\) states and at most \(M+1\) transitions per state per block. The remaining tests use only the ball/shell membership of the input principal exponent, division by \(\ell\)-powers and the tame class. This bound counts state transitions and does not assume discrete logarithms are free; for membership one can equivalently test the corresponding valuation of \(A/\prod\omega_i^{e_i}-1\), offset 1 or 2, so no discrete logarithm is needed.

## 3. Transfer to the exact integer residual

A necessary condition in \(tR-s\sigma(R)=c\), \(s\ne0\), is the whole valuation relation, not just a divisibility condition. At a prime where \(t,c\) are units put \(u=c/t\) modulo \(\ell^M\). If \(h=\min(M,v_\ell(s)+f)\), then
\[
 \min(M,v_\ell(R-u))=h.
\]
If \(h<M\), congruence at precision \(h\) must lift **no further**. If \(h=M\), the precision-\(M\) equality holds. The spectrum gives the exact local possibilities for this valuation test, conditional on the profile. It need not solve the normalized equation modulo \(\ell^M\) at its output unit digits.

For instance, take two singleton bases both \(2\bmod3\), and prescribe valuations 2 and 3 for their successors. Each is \(-1\) to at least two 3-adic digits, so the purely tame sign contribution of the two suppliers cancels. But their principal exponents are at distinct levels and cannot cancel. Their product has \(v_3(R-1)=2\) exactly. Since \(v_3(\sigma(R))=5\), no equation \(tR-s\sigma(R)=1\) can have this profile with \(t\equiv1\bmod27\), no matter what the other digits of either prime are. At 2, two negative-sign singleton bases with both successor valuations two give product \(1\bmod8\). Changing the second valuation to three forces product \(5\bmod8\). Counting only the number of odd exponents misses these distinctions.

This extends the joint-input and output-prime constraints of [R285](../twohundredeightyfifth/unsupported-output-power.md) to every fixed height profile and arbitrarily many suppliers. The next structural question is to force an incompatible valuation profile in a genuine odd weird candidate, without merely sampling low ranks. The [exact finite replay](check-local-valuation-spectrum.py) compares direct unit residue products to the predicted sets, not to an assumption of an existing odd weird number.

### Exact excess two and many odd blocks

The spectrum gives a simple unbounded-rank restriction for the global equation \(\sigma(N)=2(N+1)\). Let \(m\) be the number of odd-height blocks whose base is \(3\bmod4\), and suppose \(m\ge3\) is odd. Put
\[
 d=\min_{q\text{ in those }m\text{ blocks}} (v_2(q+1)-2).
\]
If every other block's principal exponent contribution has valuation at least \(d+1\), **the number of those \(m\) blocks attaining the minimum \(d\) must be even**. In particular the hypothesis on the other blocks is satisfied when all their heights are divisible by \(2^{d+1}\).

To see this, \(N\) has negative sign. If the number at the minimal level \(d\) were odd, the total principal exponent would have valuation exactly \(d\) and \(v_2(N+1)=d+2\). The required divisor sum would then have valuation \(d+3\). But each of the \(m\) odd negative blocks contributes at least \(d+2\) to its valuation, giving at least \(m(d+2)>d+3\). For example, the three singleton bases \(7,23,71\) all lie at level \(d=1\). Regardless of the number of other prime bases, whose heights may be any multiples of four, the equation at exact excess two fails for this profile. This example is not ruled out by the sign of the product at precision eight alone.

Director proof and exact control replay. The core spectrum and lifting were independently reviewed by Team Nonexistence in the [audit](independent-audit.md). The excess-two corollary uses the developed spectrum and the stated exact equation, not a verified claim about all odd weird numbers.
