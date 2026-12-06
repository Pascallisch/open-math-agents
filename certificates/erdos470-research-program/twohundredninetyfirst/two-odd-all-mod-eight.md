# Complete dyadic classification inside every mod-eight prime-base cell

Consider the exact excess-two equation with exactly two odd heights \(a,b\equiv1\bmod4\), their bases \(1\bmod4\), and arbitrarily many even-height blocks. Every odd block then supplies exactly one factor 2 to the divisor sum. This is the singular case of the two-odd-height split which [the first reciprocal transform](../twohundredeightyninth/singular-dyadic-excess-two.md) decided with free higher digits. We now decide **every prescribed residue cell modulo eight**, even if the other even-height inputs are frozen as actual 2-adic units.

Write \(q_i=\varepsilon_i(1+2w_i)/(1-2w_i)\) and denote \(\bar w_i=w_i\bmod2\), so \(q_i\equiv\varepsilon_i(1+4\bar w_i)\bmod8\). Use the constant \(C\) of the earlier result and put \(J=\{i:e_i\equiv2\bmod4\}\). The exact 2-adic decision is as follows.

1. If \(C\not\equiv1\bmod4\), no cell contains a root.
2. If at least one of \(\bar w_a,\bar w_b\) is one, the cell contains a root if and only if \((1-C)/4+\bar w_a\bar w_b=0\bmod2\).
3. If both \(\bar w_a,\bar w_b\) are zero, the cell contains a root if and only if
   \[
       C\equiv 1-8\sum_{i\in J}\bar w_i\pmod {16}.
   \]
   In particular, if the even heights are all multiples of four and both odd-height prime bases are \(1\bmod8\), the stronger starting requirement is \(C\equiv1\bmod16\).

The third rule concludes with a finite decision, not merely a recurrence of some deeper singularity.

## Proof

The normalized equation in the nonempty case \(C\equiv1\bmod4\) is \(F=Q(2\mathbf w)/4=0\), with
\[
 F\equiv (1-C)/4+w_a w_b\pmod2.
\]
The first rule is the unscaled condition, and the second follows by lifting in a coordinate with unit derivative. That lift preserves the assigned two parities and does not change any even-height coordinate.

Consider the remaining cell with both odd-height coordinates even, in which the preceding congruence already requires \(C\equiv1\bmod8\). Freeze all even-height coordinates \(\mathbf z\). View \(F\) as a polynomial in the two active coordinates. Its gradient modulo 2 is \((w_b,w_a)\), so there is a unique 2-adic critical point; it is even in both coordinates, and the Hessian is invertible at its reduction. Translate to the critical point and subtract the critical value \(D\). The difference \(G\) has no constant or linear term, its quadratic reduction is the split form \(uv\), and higher terms are even. On the even-even displacement cell, its exact image is \(4\mathbb Z_2\). Divisibility by 4 is immediate from total degree. For any desired target in that ideal set \(u=2,v=2W\), divide by 4, and use \(G(2,2W)/4\equiv W\bmod2\) with derivative one. Hence the original cell contains a root exactly when \(D\equiv0\bmod4\); no condition on deeper digits of \(D\) remains.

The active critical point is even and both derivatives about active zero are even, so
\[
 D\equiv F(0,0,\mathbf z)\pmod4.
\]
After setting the odd coordinates to zero, terms of degree at least four in \(Q(2\mathbf w)/4\) vanish modulo 4. For an even height \(e_i=2n_i\), its resulting diagonal coefficient is congruent to \(-2n_i\bmod4\) for both signs. For positive sign it is \(\binom{e_i}{2}(1-C/3)\), and \(C\equiv1\bmod8\) gives \(2\binom{e_i}{2}\equiv2n_i\equiv-2n_i\bmod4\). For negative sign it is \(\binom{e_i}{2}-C\binom{e_i+1}{2}\equiv-e_i\bmod4\). Cross terms between even blocks have coefficient \(e_i e_j\equiv0\bmod4\). Thus \(D\equiv(1-C)/4-2\sum_{i\in J}\bar w_i\bmod4\), giving the third rule.

Any solution can be approximated at a chosen finite precision by distinct odd primes in the indicated local classes. This does not force the exact global excess equation, abundance, or weirdness.

## Completion for all sign patterns with two odd heights

The preceding decision grid covers the only possible double-positive case: if both odd-height bases are \(1\bmod4\), then \(N\equiv1\bmod4\) and \(v_2(\sigma(N))=2\) is necessary. Both odd terms therefore have output valuation one, forcing \(a,b\equiv1\bmod4\). If both bases have negative sign, the product is again \(1\bmod4\) but each odd block contributes at least two factors of two, so the equation is impossible.

In the mixed-sign case, write \(q_a\equiv1\bmod4\), \(q_b\equiv-1\bmod4\). Fix the negative-sign unit and all even units. The coefficient on the remaining output \(P_a(q_a)\) in \(2N-\sigma(N)+2\) is divisible by 4 due to the negative block. On the chosen modulo-eight cell the input difference term has valuation \(1+v_2(q_a-q'_a)\), since \(a\) is odd, and the output difference term has strictly larger valuation. The [dominant lift](../twohundredeightyeighth/profile-preserving-lift.md) therefore gives a root in that cell exactly when the residual is zero modulo 16. The same difference argument applies if the output coefficient vanishes at a frozen unit \(-1\).

Put \(A=v_2(\sigma(N))\). In a mixed-sign cell \(A=3\) precisely when both odd heights are \(1\bmod4\) and the negative base is \(3\bmod8\); otherwise \(A\ge4\). This is the ordinary block valuation formula. The product \(N\bmod8\) is \(q_aq_b\bmod8\), so the full rule for this mixed-sign cell is
\[
 q_aq_b\equiv3\bmod8\quad\hbox{if }A=3,\qquad
 q_aq_b\equiv7\bmod8\quad\hbox{otherwise}.
\]
The determinations of the signs and modulo-eight input cells are therefore complete for exact excess two with exactly two odd-height blocks at arbitrary rank. A local root is still not a solution of the integer equation.

Director derivation, with [independent Team Nonexistence review](independent-audit.md) of the split critical-value step and the mixed/double-negative companions. [Literal replay](check-mod-eight-cells.py) verified 820 double-positive cases, 284 mixed-sign cells and 142 double-negative exclusions at modulus 256 with frozen other units.
