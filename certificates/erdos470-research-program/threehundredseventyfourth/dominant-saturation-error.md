# R374 — exact exponent inversion by the largest saturation error

Let \(A,B,C\) be positive integers. Fix distinct primes \(p_i\) and minimum
exponents \(m_i\ge1\), and seek \(A\sigma(Q)=BQ+C\) with
\(Q=\prod_i p_i^{e_i}\) and \(e_i\ge m_i\).
There is a finite exact branching rule needing no a priori upper height
bound. Put \(P_0=\prod_i p_i^{m_i}\) and \(c_i=Cp_i^{m_i+1}/(BP_0)\).

At a partially assigned node let \(T\) be the product of the exact divisor-sum
ratios for the assigned blocks and the limits \(p_i/(p_i-1)\) for its \(t\)
unassigned blocks. If \(T\le B/A\), discard the node. Otherwise put
\(\rho=1-B/(AT)\). Write \(\epsilon_i=p_i^{-(e_i+1)}\) for the unassigned
blocks. The geometric sum identity gives, at any solution,
\[
 \rho=1-\prod_{j\ {\rm unassigned}}(1-\epsilon_j)+\frac{C}{AQT}.
\]
If \(i\) is the index of the largest unassigned error, then
\[
               \epsilon_i\le \rho\le(t+c_i)\epsilon_i.
\]
For the lower bound the product is at most \(1-\epsilon_i\). For the
upper bound use \(1-\prod(1-\epsilon_j)\le\sum_j\epsilon_j\le t\epsilon_i\)
and \(AT>B\), so \(C/(AQT)\le C/(BQ)\le c_i\epsilon_i\).

Distinct bases have distinct positive prime-power errors, so successive
dominant errors decrease strictly. Branch on the next dominant index \(i\),
requiring \(p_i^{e_i+1}\in[1/\rho,(t+c_i)/\rho]\). Multiply \(T\) by
\(1-\epsilon_i\) on assignment, retain the strict order, and check the
exact integer equality at the leaves. Every interval is finite. In
particular if \(p_i>t+c_i\), **at most one exponent** is possible at that
index, because the ratio between successive powers is \(p_i\). Necessary
congruence and norm gates may be applied without loss. This differs from
R373's valuation at a single fixed base and handles simultaneously unknown
heights of all blocks.

## First support layers in the E942 witness lane

Use \(A=104,B=105,C=157\) for the
[R372 candidate system](../threehundredseventysecond/adjacent-minimum-two-targets.md#exact-arithmetic-for-the-new-second-target).
The earlier reciprocal budget requires at least seven \(Q\)-primes with
631 or eight without 631. Consider those two minimum counts only. Put
\(L=105/104\). For the largest fresh base \(q\), let \(U_0\) include the
saturated factors at 317, at 631 if present, and for the smallest eligible
distinct primes until only \(q\) remains uncounted. Those other bases are
\(947,953,967,971\) with 631 and \(947,953,967,971,977,983\) without.
In both cases \(U_0<L<U_0 q/(q-1)\), hence \(q<L/(L-U_0)\).
The exact upper endpoints are \(2204976116036232000/1438049645129663\)
and \(3354475664833076044800/659298558246940943\); the integer caps
are 1533 and 5087.

The lower bounds \(Q\ge317^4\cdot631\cdot947^5\) with 631 and
\(Q\ge317^4\cdot947^7\) without give \(C/(104Q)<10^{-27}\) in either
scope. Let \(U=\prod_{p\mid Q}p/(p-1)\). Since \(e_{317}\ge4\) and
every other height is at least one, \(\sum\epsilon_i<9\cdot10^{-6}\)
in either scope, using \(317^{-5}+631^{-2}+5/947^2\) and
\(317^{-5}+7/947^2\), respectively. Thus \(L<U\le L+10^{-5}\)
is necessary, using \(I(Q)\ge U(1-\sum\epsilon_i)\) and exact rational
comparison. The ordered-support traversal tests this interval by cross
multiplication and cuts an entire suffix only when even its smallest
eligible primes' saturated product fails to exceed \(L\).

The optional root filter sharpens the shell without rounding errors. Each
first error is at most \(\rho\), so choose the smallest power \(P_i\ge1/\rho\)
consistent with minimum exponent one, or even at least two when
\(p_i\equiv2\pmod3\), and even at least four at 317. Then
\(\epsilon_i\le1/P_i\). With \(S=10^{12}\) one may reject if
\[
       S\rho>1+\sum_i\left\lceil S/P_i\right\rceil ,
\]
since the shifted surplus contributes less than one scaled unit.
The largest denominator \(104\prod_i p_i\) is bounded by
\(104\cdot317\cdot5087^7<3\cdot10^{30}\). The accepted shell has
\(\rho<10^{-5}\), giving a scaled numerator below \(3\cdot10^{37}\).
A power \(P_i\) can overshoot the threshold by at most a factor \(5087^2\)
in the stepping loop and is initially at most \(5087^5\), so all
intermediate powers stay below \(8\cdot10^{37}\). The scaled upper sum
is at most \(S\cdot9\cdot10^{-6}+9\). These fit signed 128-bit arithmetic.
The subsequent recursion uses arbitrary-precision Python.

In both scopes \(c_i\le1\) already from the minimum heights, as
\(157\cdot5087/(105\cdot317^6)<1\), and \(t+1\le9<317\).
There is therefore at most one exponent per proposed next base.
The replay imposes the necessary 317 classes and block divisor-sum
coprimalities from [R373](../threehundredseventythird/e942-reverse-and-norm.md)
and checks exact equality only at leaves.

Team Nonexistence independently checked the dominant-error proof and
algorithm, exact support caps, shell coverage and arithmetic headroom.
Larger supports and the general existence question remain open.

## Reproducible scope and outcomes

| Exact number of \(Q\)-primes | 631 | \(U>L\) | Shell | Input to height recursion | Height nodes | Exact equalities |
|---|---|---:|---:|---:|---:|---:|
| 7 | yes | 92,841 | 11,488 | 11,488 | 50,232 | 0 |
| 8 | no | 94,677,209 | 8,583,623 | 1,685,888 | 9,936,690 | 0 |

The rank-seven support counts and complete shell digest were also reproduced
by a separate sieve with integer endpoint inversion on the last prime.
The height solver uses exact positive controls for arbitrary coefficients.
The optional root-filtered stream is the input to the rank-eight height
receipt, even though the historical receipt uses the default shell label.

From this and the earlier rank floor, any \(Q\) in the E942 system has
at least eight distinct primes with 631 or nine without it. Both statements
allow **arbitrary exponents**, but they are only about this one exact
witness lane.

Replay from this directory with a compiler supporting signed 128-bit integers.

```sh
g++ -std=c++17 -O3 supports.cpp -o /tmp/erdos470-r374-supports
/tmp/erdos470-r374-supports > 631-shell.tsv
python -BI independent-shell631.py
python -BI height.py 631
/tmp/erdos470-r374-supports no631 filter | python -BI height.py no631 pipe
```
