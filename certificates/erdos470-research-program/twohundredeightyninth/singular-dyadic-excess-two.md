# Singular dyadic profiles of exact excess two

We study the full equation \(\sigma(N)=2(N+1)\), with formal independent unit inputs \(q_i\) for the prime blocks and fixed positive heights \(e_i\). A local root is a tuple of 2-adic units satisfying the equation with the indicated signs and divisor-sum valuations. Necessity applies to actual odd prime inputs. Sufficiency at 2 concerns local roots, or prime inputs approximating them to any finite precision, not odd weird numbers. The issue here is precisely the low-odd-height boundary left by [R288](../twohundredeightyeighth/profile-preserving-lift.md).

## I. Two odd heights, both supplying exactly one factor of two

For this profile, both bases are \(1\bmod4\) and both odd heights \(a,b\) are \(1\bmod4\). Prescribe arbitrarily the signs modulo 4 of all even-height bases. Define the odd integer
\[
 C=\frac{a+1}{2}\frac{b+1}{2}
   \prod_{\substack{e_i\text{ even}\\q_i\equiv1\bmod4}}(e_i+1).
\]
**A local root with these signs exists exactly when \(C\equiv1\bmod4\).** This completely decides this singular branch when the signs and heights are fixed and the higher input digits are free. An explicit nonsingular cell after rescaling has the first odd-height base \(5\bmod8\) and the second base \(1\bmod8\) when \(C\equiv1\bmod8\), or \(5\bmod8\) when \(C\equiv5\bmod8\). This does not classify every finer input cell.

Write \(q_i=\varepsilon_i(1+z_i)/(1-z_i)\), \(z_i=2w_i\), with \(\varepsilon_i=1\) for base \(1\bmod4\) and \(-1\) for base \(3\bmod4\). This is a bijection between \(w_i\in\mathbb Z_2\) and the specified sign class of the base. The sign of the input product is positive because every negative-sign height is even. Clear the denominator \(\prod_i(1-z_i)^{e_i}\), which is always odd. The \(2(N+1)\) side divided by 4 is then the even-total-degree part \(L(\mathbf z)\) of \(\prod_i(1+z_i)^{e_i}\). For a positive-sign block the transformed output factor is
\[
 B_i(z_i)=\sum_{k\ge0}\binom{e_i+1}{2k+1}z_i^{2k},
\]
and for a negative-sign even block it is \(\sum_{k\ge0}\binom{e_i+1}{2k}z_i^{2k}\). These follow by summing the geometric sequence after clearing \((1-z_i)^{e_i}\). For each of the two odd positive-sign blocks divide \(B_i\) by 2. This is coefficientwise integral, since for every odd \(j\), \(j\binom{e_i+1}{j}=(e_i+1)\binom{e_i}{j-1}\). Let \(Q=L-\prod_i B_i^\ast\) denote the discrepancy with these normalized factors. Its constant is \(1-C\).

Modulo 8 at \(\mathbf z=2\mathbf w\), only terms of degrees 0 and 2 matter. The diagonal coefficients in \(Q\) are even: for even \(e\), both \(\binom{e+1}{3}\) in the positive case and \(\binom{e+1}{2}\) in the negative case agree with \(\binom e2\) modulo 2, and all other constant factors are odd. For the odd positive block, \(\binom e2\) and \(\binom{e+1}{3}/2\) are both even since \(e\equiv1\bmod4\). Only the cross term between the two odd blocks has an odd coefficient, since all cross coefficients come from \(L\) and are \(e_i e_j\). Thus
\[
 Q(2\mathbf w)\equiv1-C+4w_a w_b\pmod8.
\]
Necessity follows. When \(C\equiv1\bmod4\), the polynomial \(Q(2\mathbf w)/4\) is integral and equals \((1-C)/4+w_a w_b\) modulo 2. Choose \(w_a=1\) and the indicated parity of \(w_b\), and freeze all other coordinates anywhere in \(\mathbb Z_2\). The \(w_b\) derivative is a unit, giving the exact profile-preserving local lift. In particular, if all even heights are divisible by four, the two odd heights cannot be \(1\) and \(5\) modulo 8 in either order, no matter what signs the even-height bases have.

## II. One positive odd block, supplying exactly two powers of two

Here the odd height \(a\) is \(3\bmod8\). Define
\[
 C=\frac{a+1}{4}\prod_{\substack{e_i\text{ even}\\q_i\equiv1\bmod4}}(e_i+1),
 \qquad J=\{i:e_i\equiv2\bmod4\}.
\]
The same transform applies, now dividing the unique odd positive-sign factor by 4 coefficientwise. The exact discrepancy is again \(Q=L-\prod_i B_i^\ast\), with constant \(1-C\). Here every degree-two coefficient is even, so \(C\equiv1\bmod8\) is necessary. If this holds, \(Q(2\mathbf w)/8\) is an integer polynomial with reduction modulo 2
\[
 \frac{1-C}{8}+w_a^2+\sum_{i\in J} w_i^2+w_a\sum_{i\in J}w_i.
\]
Indeed for a positive-sign block its degree-two coefficient divided by its odd constant is \(\binom{e_i}{2}/3\), regardless of normalization. With \(C\equiv1\bmod8\), subtracting this ratio times \(C\) from \(\binom{e_i}{2}\) and dividing by 2 yields \(\binom{e_i}{2}\bmod2\). For negative even blocks the analogous subtraction divided by 2 has parity \(e_i/2\) since the ratio is \(\binom{e_i+1}{2}\). The surviving cross terms are exactly \(w_a w_i\) at \(i\in J\). Terms of degree at least four have even coefficients after the substitution and division by 8.

If \(J\) is nonempty and \(C\equiv9\bmod16\), there is an exact local root: take \(w_a=1\) and the remaining coordinates initially zero, then lift in any coordinate of \(J\) with its derivative odd. If \(C\equiv1\bmod16\), a root must have \(w_a\) even and \(\sum_{i\in J}w_i\) even, since \(u^2+uv+v^2\) is anisotropic over \(\mathbb F_2\). This is only a necessary refinement of the deeper case. In particular, if all even heights are divisible by four, the initial necessity excludes \(a\equiv11\bmod16\), independently of the signs of the even bases.

## III. One negative odd block in the undominated regime

Let \(q^a\) be the sole odd-height block, with \(q\equiv-1\bmod4\), and set \(A=v_2(\sigma(N))\), \(b=\min_{e_i\text{ even}}v_2(e_i)\) (infinity if there is no even block). Any exact excess-two instance has \(A\ge3\), since \(N\equiv-1\bmod4\). If \(b\ge A-2\), then \(v_2(a+1)=2\) is necessary. Moreover for every \(1\le k\le\min(A-1,b+3-A)\) one must have
\[
  3a\equiv1\pmod{2^{k+2}} .
\]
In particular a fully **undominated** profile of this type has \(b\ge A-1\) by the R288 condition, so necessarily \(a\equiv11\bmod16\).

For the proof, the product \(U\) of the even-height blocks satisfies \(U\equiv1\bmod2^{b+2}\) by the ordinary dyadic power formula. Hence when \(b\ge A-2\) the valuation of \(N+1=q^aU+1\) is \(A-1\) exactly, and therefore the same is true of \(q^a+1\). For odd \(a\) this is \(v_2(q+1)\). But LTE gives \(A=v_2(q+1)+v_2(a+1)-1\), so \(v_2(a+1)=2\).

Divide \(\sigma(N)=2(N+1)\) by \(2(q+1)\) in \(\mathbb Z_2\). The divided left side is
\[
 \frac12\sum_{j=0}^{(a-1)/2}q^{2j}\ \prod_{e_i\text{ even}}\sigma(q_i^{e_i})
 \equiv (a+1)/4\pmod{2^k}.
\]
Indeed \(-q\equiv1\bmod2^{A-1}\), so \(q^2\equiv1\bmod2^A\), and each even output is \(1\bmod 2^{v_2(e_i)}\) by applying LTE to \(P_{e_i}(x)-1=xP_{e_i-1}(x)\). The divided right side is
\[
 \frac{q^a+1}{q+1}+\frac{q^a(U-1)}{q+1}
 \equiv a\pmod{2^k}.
\]
The first quotient is a geometric sum in \(-q\), and the correction has valuation at least \(b+3-A\). This proves the stated congruence; infinity for \(b\) is interpreted by taking \(U=1\).

These are structural restrictions on particular exact-excess profiles, not a nonexistence proof. Sections I and II classify or restrict local profiles, and Section III additionally rules out actual integer profiles that fail the derived congruence. None of them assumes a bound on rank or size.

Director derivation, with all three branches [independently audited by Team Nonexistence](independent-audit.md). [Exact arithmetic replay](check-singular-dyadic.py) checks 1,240 transformed cases, 360 lifts and 1,015 negative-odd normalizations.
