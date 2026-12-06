# Dot's adaptive two-adic prefix bounds and the unresolved boundary strip

Dot's actual [E470-R1 return](incoming/dot/original.md), c0d0e9cb52a57d3662b51dccd077f11d8dd25e6f, verifies the exact marked-prefix theorem R283, including its ties, nonempty singleton guard and the reserve-divisibility hypothesis. The body is attributed to Dot; the GitHub transport is unsigned. This is not an R282 verdict or a verdict on the separate deletion-rigidity computation.

For an abundant odd \(N\), use the complete-block variables \(w_i,z_i,W_S,Z_S,F_S\) of [R283](../twohundredeightythird/marked-prefix-envelope.md). The two terms of \(F_S=\sigma(H)\prod p_i-2H\prod(p_i-1)\) have valuations
\[
       x(S)=v_2(\sigma(N))-\sum_{i\in S}v_2(\sigma(A_i)),\qquad
       y(S)=1+\sum_{i\in S}v_2(p_i-1).
\]
These are exact because the marked input primes and the cofactor are odd on their respective primitive factors. The valuation of \(F_S\) is the smaller if they differ and at least one more if they tie. Thus set \(g(S)=2^{\min(x,y)}\) off ties, with \(g(S)\) at ties at least this baseline (in applications take twice the baseline, or any established further factor). Our optimization scores \(g(S)W_S-\sigma(N)Z_S\).

**Dot's two anchored exact rules.** For supersets of a required anchor with \(x\le y\), use \(g_X=2^x\), incorporating \(2^{-v_2(\sigma(A_i))}\) into each free \(w_i\). Free singleton factors now have weight below 1 and can be dropped unless nonemptiness requires them. Other free factors have adjusted weight strictly above \(z_i\): for odd height \(\ge3\) the normalized ratio is the odd part of \(\sigma(A_i)\) divided by \(p_i\). The odd part is at least the mean of \(1,p_i^2,\ldots,p_i^{a_i-1}\) by LTE on the sum of the \((a_i+1)/2\) terms, hence exceeds \(p_i\). At even height the ratio is already greater than one. Apply the original monotone prefix comparison to the adjusted weights. Similarly, below a maximal allowed anchor with \(y\le x\), use \(g_Y=2^y\), absorbing \(2^{v_2(p_i-1)}\) into the weights, which all exceed \(z_i\). In either direction an equality tie can occur only at the anchor, which must be compared separately with its true chosen value. Retain the nonempty singleton guard when it applies.

## Director refinement without a fixed anchor

Let \(\Delta(S)=y(S)-x(S)\) and \(c_i=v_2(p_i-1)+v_2(\sigma(A_i))>0\); a new marked block increases \(\Delta\) by precisely \(c_i\). Consider any interval of subsets with compulsory marks and a free allowed set. If a maximizer is on the strictly positive side and its slack satisfies
\[
      \Delta(S)\ge\max_{i\ {\rm removable\ from}\ S} c_i,
\]
then all one-mark additions and removals remain on its side or at the tie. Its own score is exactly the positive-side baseline. Every adjacent true score is at least the adjacent positive-side baseline, so none of those baseline changes can improve the objective. The original threshold inequalities therefore force the **unconstrained positive-side prefix order** on the free adjusted weights, after dropping factors at most one and separately accounting for the singleton guard. On the negative side the corresponding condition is
\[
      -\Delta(S)\ge\max_{i\ {\rm addable\ to}\ S} c_i,
\]
and the same proof uses the negative-side prefix order. Interpret a maximum over no moves as zero.

Thus outside \(\lvert\Delta(S)\rvert<\max_{i\ {\rm free}}c_i\), the two ordinary sorted prefix lists and the allowed singleton guard are complete. Ties lie inside that strip. With no free blocks only the sole eligible subset needs testing. This is a localization of the unresolved optimization, **not a polynomial algorithm for the remaining strip** and not any semiperfection assertion.

Independent director [exact replay](check-adaptive-prefix.py) reconstructs 3,104 actual saturation products, 209 ties, 3,313 anchored optima and 636 unrestricted-interior maximizing subsets. Team Nonexistence independently confirmed the strip extension, including ties and singleton boundaries. Original baseline and anchor rules credited to Dot.
