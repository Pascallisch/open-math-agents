# Complete exclusion of the shared-supplier branch \(q+1=27\cdot2^u\)

There is no odd integer of the form
\[
 N=qH,\qquad H=\prod_i p_i^{2a_i}>1,\qquad
 a_i\ge1,\quad q\nmid H,\quad p_i+1\mid q+1,\quad
 q+1=27\cdot2^u,
 \qquad \sigma(N)=2N+2 .
\]
Here \(q\) and all \(p_i\) are odd primes. There is no imposed bound on the supplier length \(u\), the number of receivers, their prime sizes, or their even exponents. The restriction on \(q+1\) is **both** pure \(\{2,3\}\) prime support and exact 3-adic valuation 3. This is not an exclusion of all excess-two odd numbers.

The [R281 theorem and its exact endpoint certificates](../twohundredeightyfirst/v3-height-intervals.md) leave only \(u\ge61\). Its support/height relaxation for this range gives 352 initial boxes. We refine these boxes by adjoining potential receiver factors in two finite stages, with exact upper bounds on the entire still infinite tail. No assumption about the primality distribution on that tail is needed.

## Three additional exact filters

From \((q+1)(2H-\sigma(H))=2(H-1)\), write \(D=2-I(H)\). If a box guarantees \(H\ge Z>1\), then
\[
 \frac{2(1-1/Z)}{27\cdot2^u}\ \le D <\ \frac{2}{27\cdot2^u}.
\]
For a given index box \([l,h]\) including its tail allowance, replace the range for \(D\) by \([2-h,2-l]\). The lower inequality for \(D\) gives an exact lower bound on \(2^u\), and the upper inequality gives an upper bound if \(2-h>0\). The program conservatively includes even an equality at the upper endpoint. Integer powers of 2 are compared using numerator and denominator bit lengths and exact integer comparisons. When only a short finite set of possible \(u\) remains, it may be dropped if all corresponding \(q\) are provably composite. This primality screening is optional for a box too large to check, and no claim is made about any value passing it.

For the dyadic test, \(2H-\sigma(H)\) is odd since \(H\) is an odd square. Thus \(v_2(H-1)=u-1\ge60\). If an omitted receiver is \(p=2^a3^c-1\) with \(p+1>C\) and \(0\le c\le3\), its even power is 1 modulo \(2^{a+1}\). Let \(K\) be the smaller of 60 and the minimum \(a+1\) across the first omitted slot of each \(c\). In a box, each unfixed selected \(p\) has \(p^{e_p}\equiv1\) modulo \(2^{v_2(p^2-1)}\), since \(e_p\) is even. Therefore the product of all **fixed** factors must be 1 modulo
\[
 2^{\min(\{K\}\cup\{v_2(p^2-1):p\text{ selected with unfixed exponent}\})}.
\]
This is a necessary congruence, not an assertion that all remaining exponents can attain the required residue.

Finally, exact excess two implies \(\gcd(N,\sigma(N))=1\). For a fixed finite support \(P\), the value \(\gcd(\sigma(p^e),\prod_{r\in P}r)\) must be 1 for every selected factor. Here \(\sigma(p^e)=1+p+\cdots+p^e\) for a genuine receiver prime. Rechecking this gcd when further receivers are selected can discard a fixed height or raise the floor of an unfixed one. Each discarded height is forbidden; a valid height in the existing box remains covered. Even if a provisional grid slot were composite, no actual receiver could use it, so these tests cannot then eliminate an actual candidate.

## Exact coverage, including the infinite tail

In each stage we add the slots with \(B<p+1\le C\) and \(p+1=2^a3^c\), \(0\le c\le3\). Divide by small primes and use strong probable-prime tests **only to reject** a witnessed composite. A value passing all tests is just a possible slot in the overestimate, not a certified prime. For every actual selected slot, \(p^{e_p}\) has index in \([1+p^{-1}+p^{-2},\,p/(p-1)]\). We take both presence and absence branches and use the larger finite product as the remaining-support allowance. We keep the inherited lower and upper factors of all previously selected slots. After selecting the enlarged finite support, we check its cross-gcd constraints and continue splitting height ranges, always retaining a state if a depth or dispersion limit prevents further splitting. No unresolved height is treated as exhausted.

For each \(c\), let \(x_c\) be the first \(2^a3^c>C\). The total logarithmic contribution beyond \(C\) is bounded by
\[
 S_C=\sum_{c=0}^3\frac{2}{x_c-2},
\]
because for each \(j\ge0\), \(1/(2^j x_c-2)\le2^{-j}/(x_c-2)\). We use the exact rational multiplier \(1/(1-S_C)\) as the tail index cap, accounting even for composite slots above \(C\). The unknown tail is not truncated out of the inequality.

The definitive run is:

| Grid cutoff | Incoming boxes | Added possible slots | Retained boxes |
| --- | ---: | ---: | ---: |
| \(2^{62}\) | 352 | 10 | 28 |
| \(2^{82}\) | 28 | 4 | 0 |

At the last stage each previous box can already be rejected at its support root, after substituting the full saturated allowance for the four new slots plus the entire residual tail cap. Thus any putative supplier with \(u\ge61\) is excluded. The cutoffs bound the explicit part of the *calculation*, not the candidate's \(q\), height or support. The finitely many smaller suppliers had already been handled at all heights by R281.

[Exact integer and rational replay](refine-discrete-v3.py) · [Inherited support/height routine](base-v3-boxes.py) · [Expected output](refine-discrete-v3.out) · [Independent audit](discrete-v3-box-audit.md). The director derived the discrete windows, dyadic and cross-output filters and tail refinement. Team Nonexistence checked their mathematical scope and replayed the result. The \(v_3(q+1)=4\) and higher values, other supplier supports, and the original problem remain open.

An [alternate exact replay](alternate-v3-replay.py) at cutoffs \(2^{63},2^{81}\) disables the discrete supplier-window filter entirely and also closes the branch, with stages \(352\to11\to0\). [Output](alternate-v3-replay.out). It is a different arithmetic route inside the same audited representation, not a claim of an unrelated general nonexistence proof.
