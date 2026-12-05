# One moving output prime imposes a quadratic valuation cost

In the [elementary menu](elementary-successor-menu.md), suppose exactly one outside prime \(\ell\) occurs. Call a square block long if its odd successor \(n=e+1\) exceeds \(\max(L^2,M,5)\).

The elementary menu forces each long successor to be prime. For such a prime \(n\), the full value
\[
\sigma(p^{n-1})=\Phi_n(p)=\ell^{v_p}
\]
is a single prime power. In fact fixed primitive outputs would need to exceed \(n>M\); the only possible nonprimitive exception is \(n\) itself, which exceeds \(M\) and cannot be the primitive output \(\ell\equiv1\bmod n\). With only one outside prime, this forbids the exception. It also gives \(n\mid\ell-1\).

Ljunggren's theorem on square repunits says the only positive integer \((p,n,y)\) with \(p>1,n>2\) and \(\Phi_n(p)=(p^n-1)/(p-1)=y^2\) for prime \(n\) are \((3,5,11)\). The other repunit-square solution is \((7,4,20)\) at composite length 4. Thus for the long prime successors here, \(v_p\) is **odd**. This theorem does not exclude higher odd valuations.

For each fixed long successor \(n\), let \(m_n\) be the number of distinct input bases with that exponent. The values \(\Phi_n(p)\) increase strictly with \(p\), hence these bases consume *distinct* positive odd valuations of the same \(\ell\). Their sum is at least \(1+3+\cdots+(2m_n-1)=m_n^2\). Therefore
\[
 \sum_{n}m_n^2\ \le\ v_\ell(\sigma(U)).
\]
If at most \(s\) prime divisors of \(\ell-1\) lie above the chosen long cutoff, the total number of long blocks is at most \(\sqrt{s\,v_\ell(\sigma(U))}\). If \(s=1\), a total outside valuation of 1, 2 or 3 permits at most one long block. Short blocks may consume additional copies of \(\ell\). The parity of the outside contribution from the long blocks equals their count modulo 2.

For the 8633/8064 precursor \(U\) is coprime to 3, so the positive square exception \((3,5,11)\) already cannot occur. The cutoff 5 can be omitted in that application if the full prime power condition still holds. The moving-output restriction is a hypothesis, not a consequence for all possible precursors, and the shared primitive output need not have a bounded size.

The exceptional factor must not be stripped before invoking Ljunggren. For example \(\Phi_3(313)=3\cdot181^2\), so removing the valid exceptional factor 3 leaves an even valuation, without contradicting the theorem. The simpler genuine square repunit is \(\Phi_5(3)=11^2\). Both examples are exact arithmetic controls and neither is a precursor.

Director derived the output valuation cost and grouping bound. The literature scout checked Ljunggren's hypotheses directly, and Team Existence independently verified the monotonicity/valuation argument and countercontrol. [Ljunggren's original 1943 paper](https://msleziak.com/temp/Ljunggren.pdf) · [Modern statement, Lemma 2.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/800FF46D060548422092312A48D6D799/S0004972713000981a.pdf#page=3) · [Exact replay](check-successor-menu.py)
