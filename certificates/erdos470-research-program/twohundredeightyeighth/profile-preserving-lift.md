# Full local lifting with prescribed output valuations

Let \(P_e(x)=1+x+\cdots+x^e\) and consider
\[
 F(\mathbf x)=t\prod_i x_i^{e_i}-s\prod_i P_{e_i}(x_i)-c,
 \qquad s\ne0,\quad \ell\nmid tc,
\]
over the units at a prime \(\ell\). Fix all positive heights, the tame base classes used in [R287](../twohundredeightyseventh/local-valuation-spectrum.md), and **finite, exact** prescribed valuations \(f_i=v_\ell(P_{e_i}(x_i))\). A unit base need not itself be an integer prime for the single-prime lifting claim.

Suppose there is one index \(i\) with
\[
 \lambda_i=v_\ell(e_i),\qquad
 \alpha_i=v_\ell(s)+\sum_{k\ne i} f_k>\lambda_i .
\]
The largeness is in the coefficient of **one block after the other actual outputs are included**. It need not come from divisibility of \(s\). Set \(j_i=1\) for a constant-valuation tame class at odd \(\ell\), \(j_i=2\) at 2, and in the variable-valuation class set
\[
 j_i=f_i-v_\ell(e_i+1)+1
 \quad(\ell\text{ odd}),\qquad
 j_i=f_i-v_2(e_i+1)+2
 \quad(\ell=2).
\]
These variable depths are respectively at least 2 or 3. Every class modulo \(\ell^{j_i}\) realizing the required valuation preserves it under all lifts. This follows from the LTE formulas: when \(\ell\) is odd the defining \(v_\ell(x_i^{d_i}-1)\) is \(j_i-1\), and when \(\ell=2\) the defining \(v_2(x_i+1)\) is \(j_i-1\). In constant-valuation classes the tame residue itself suffices.

Write \(m_i=j_i+\lambda_i\). Under the indicated dominance there is an exact \(\ell\)-adic solution with the **whole labelled profile** if and only if the R287 product spectrum for that profile contains
\[
 t^{-1}(c+\eta)\pmod{\ell^{m_i}},
\]
where \(\eta=0\) except when \(\ell=2,\ f_i=0,\ \alpha_i=\lambda_i+1\); then \(\eta=2^{m_i-1}\). For implementing the spectrum, one may take precision at least \(m_i\) and strictly larger than each \(f_k\) to see their exact values, then reduce the product set to precision \(m_i\). This can be applied to any dominant index independently; no prior assumption of a root is needed.

## Proof by exact difference valuation

Given any unit representative vector with the prescribed profile, keep every variable other than \(x_i\) fixed and vary that coordinate in its class modulo \(\ell^{j_i}\). Write \(T=t\prod_{k\ne i}x_k^{e_k}\) and \(S=s\prod_{k\ne i}P_{e_k}(x_k)\), so the single-coordinate function is \(T x^{e_i}-S P_{e_i}(x)-c\). The first coefficient is a unit and \(S\) has valuation \(\alpha_i\). For \(x\ne y\) in the class, LTE gives
\[
 v_\ell\big(T(x^{e_i}-y^{e_i})\big)=v_\ell(x-y)+\lambda_i ,
\]
including the dyadic case since \(x\equiv y\bmod4\). The difference \(P_{e_i}(x)-P_{e_i}(y)\) is divisible by \(x-y\), so the whole output term's difference has strictly larger valuation. Therefore
\[
 v_\ell(F(x)-F(y))=v_\ell(x-y)+\lambda_i.
\]
The image of this residue ball under the single-coordinate map is **all** of \(F(x_i)+\ell^{m_i}\mathbb Z_\ell\): the displayed valuation map, after division by \(\ell^{m_i}\), takes the \(\ell\) possible next input digits bijectively to the \(\ell\) next output digits. Repeating in every finite ring and taking the compatible limit proves the image assertion and constructs a unique root on the selected coordinate ball whenever \(F(x_i)\equiv0\bmod\ell^{m_i}\).

In variable cases \(j_i\le f_i+1\), and in odd-prime constant cases \(j_i=1\le f_i+1\), so dominance implies \(\alpha_i+f_i\ge m_i\). The same holds for dyadic constant cases with \(f_i\ge1\) or with \(\alpha_i\ge\lambda_i+2\). The sole remaining case is dyadic \(f_i=0,\alpha_i=\lambda_i+1\) and \(j_i=2\), where the divisor-sum term has exactly valuation \(m_i-1\) and therefore equals \(2^{m_i-1}\bmod2^{m_i}\) irrespective of its odd unit. Thus the residue of \(F\) modulo \(\ell^{m_i}\) is completely determined by the input product and the fixed constant \(\eta\). Construct a starting vector from the spectrum, then lift as above preserving every labelled valuation. Necessity also follows from this residue reduction.

## Two useful boundaries

- If two distinct factors contribute positive valuation and at least one such factor has height prime to \(\ell\), that factor is a dominant coordinate even when \(s\) is a unit. The full equation then lifts exactly when the corresponding capped-spectrum product test allows it. This is stronger than ignoring the unit digits of \(\sigma\), and unlike the [globally deep-coefficient slab](../twohundredseventyfourth/scaled-terminal-lifting.md) it can work when every bit of the needed depth comes from other divisor-sum blocks.
- In the dyadic exceptional translation, take \(t=s=1\), heights \((2,1)\), the singleton base \(3\bmod8\) with \(f_2=2\), and \(f_1=0\). The index with height two has \(\lambda_1=1,\alpha_1=2\), and the input product is \(3\bmod8\). Thus \(c\equiv7\bmod8\) is necessary and sufficient in that local profile. Taking the unshifted target \(c\equiv3\) would be wrong even though \(s\) is odd.

This theorem gives an exact characterization in the indicated nonsingular regime **with profile held fixed**. When no index satisfies the dominance condition, output and input derivatives may cancel and this argument gives no claim. Solutions for distinct primes \(\ell\) can be approximated simultaneously at finite precisions by actual prime bases via CRT/Dirichlet; separate solutions do not give a single integer tuple solving the equation exactly, and they imply neither abundance nor weirdness.

## Nonunit product coefficient and the exact excess-two equation

The same argument permits arbitrary \(c\) and nonzero \(t\). Put \(\tau=v_\ell(t)\), replace \(\lambda_i\) by \(b_i=\tau+v_\ell(e_i)\) in the dominance condition, image depth and dyadic translation, and test
\[
 tR\equiv c+\eta\pmod{\ell^{j_i+b_i}}.
\]
If \(\ell^\tau\nmid c+\eta\), the profile is impossible. Otherwise divide this congruence by \(\ell^\tau\), invert \(t/\ell^\tau\), and test the resulting unit target modulo \(\ell^{j_i+v_\ell(e_i)}\). A nonunit target is impossible. The proof is identical: the first term of the difference acquires exactly \(\tau\), while the second term still has strictly larger valuation. All other steps use \(b_i\) in place of \(\lambda_i\).

For example, exact excess two is \(2N-\sigma(N)=-2\). At 2, \(\tau=1\). An odd-height coordinate is dominant whenever the **other** divisor-sum blocks supply at least two powers of two in total. Thus in every profile with at least three odd-height blocks there is a dominant coordinate. In that regime the complete dyadic solution test for specified valuations is a product-spectrum test, with the exact unit digits of the full equation lifted automatically once the starting test passes. The same argument applies to many profiles with two odd heights if the other odd block's contribution is at least two. It does not assert that actual bases in a global solution can be moved freely.

## Localization of the remaining singular profiles

Let \(A=v_\ell(s)+\sum_i f_i\) and \(b_i=\tau+v_\ell(e_i)\). Failure of all dominance tests means \(A-f_i\le b_i\) for every \(i\). For two distinct indices this implies
\[
 A+v_\ell(s)\le b_i+b_j,
\]
because \(f_i+f_j\le A-v_\ell(s)\). Across all \(n\ge2\) indices it implies \((n-1)A+v_\ell(s)\le\sum_i b_i\). These are necessary for singularity here, not necessarily sufficient and not a claim that a locally singular profile is inconsistent. In particular at a prime where \(t\) is a unit and two heights are prime to \(\ell\), every profile with \(A>0\) is decided by the dominant-coordinate rule.

Director derivation. Team Nonexistence confirmed the valuation isometry, translated dyadic boundary, exact finite-valuation preservation and nonunit coefficient extension in its [independent audit](independent-audit.md) and follow-up. [Direct residue replay](check-profile-preserving-lift.py) reproduced 866 complete profile images, including 30 dyadic translations and 213 nonunit product coefficients.
