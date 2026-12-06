# First-abundance power cuts cannot be forced independently in two directions

Let N be odd and strictly primitive abundant, E=σ(N)−2N>0. For a full prime-power block Q=p^a, let h=N/Q, m=N/p and d=2m−σ(m)>0. Pascal's deletion identity, used by the first-abundance specialist, is
$$
E=\sigma(h)-p d,\quad 0<E<\sigma(h)<2h .
$$
If b=p^j for 1≤j≤a is an eligible cut, E<b \ell(N/b), with \(\ell\) denoting the least prime factor, then put C=p^{j−1}h. The exact two-target test in C is
$$
D_j\in\mathcal S(C)\quad\text{or}\quad D_j+b\in\mathcal S(C),
\qquad D_j=\sigma(C)-E=pd+\sigma(h)(\sigma(p^{j-1})-1).
$$
This follows by complementing the low-target compression among all divisors of C. The marked divisor may be necessary. For the **top** cut b=Q, with s=\ell(h), the first-abundance specialist showed that \(Qs+p>\sigma(h)\) forces eligibility, because d≥1. The purely size-based condition \(Q^2s\ge2N\) suffices. This is a forcing theorem for the cutoff, not for either membership.

## Simultaneous actual and coarse cuts

Choose any k≥2 distinct prime directions with eligible bᵢ=pᵢ^{jᵢ}, full blocks Qᵢ=pᵢ^{aᵢ}, complementary H=N/∏Qᵢ and sᵢ=\ell(N/bᵢ). Define δᵢ=dᵢ/pᵢ^{aᵢ−1}, and put I(Q)=σ(Q)/Q. For each chosen direction,
$$
\frac{b_i}{Q_i}s_i+\delta_i
=\frac{b_i s_i+p_i d_i}{Q_i}
>
\frac{\sigma(N/Q_i)}{Q_i}
=\frac{\sigma(H)}{Q_i}\prod_{j\ne i}\sigma(Q_j).
$$
Multiplication and cancellation give the exact necessary condition
$$
\prod_i\Big(\frac{b_i}{Q_i}s_i+\delta_i\Big)
>\sigma(H)^k\prod_i Q_i^{k-2}\prod_i I(Q_i)^{k-1}.
$$
For two chosen directions in an odd abundant N, H>1 because the saturated two-prime index is at most 15/8. Let \(t=\ell(H)\). Since H divides N/bᵢ, each sᵢ≤t. In particular actual simultaneous cuts require
$$
\max(\delta_1,\delta_2)>\sigma(H)\sqrt{I(Q_1)I(Q_2)}-t .
$$
This keeps a substantial normalized predecessor deficiency in at least one direction, rather than treating all eligible cuts as independent.

The coarse, independently sufficient cutoff \(b_i s_i+p_i>\sigma(N/Q_i)\) can hold for **at most one prime base** in any odd abundant N. Indeed, if it held twice, the same product argument could use dᵢ=1 in both inequalities. Each left normalized factor would be at most \(t+1\), since \(b_i\le Q_i\) and \(p_i\le Q_i\). Yet \(\sigma(H)\ge H+1\ge t+1\) and \(I(Q_i)>1\), a contradiction. In particular the dominant-block size condition cannot force two top cuts at once. This is a limitation of the coarse criterion, not a claim that there cannot be two actual cuts.

## Evidence and scope

At actual excess 6 for N=8925 and cut b=5, the reduced core is C=357. It cannot hit 6, while 6=5+1 uses the marked coin. The dual targets 570 and 575 show the same exact one-sided hit. For N=351351 at excess 18, the four simultaneous marks 9,7,11,13 reduce the core to 3, and 7+11 is the unique actual representation. The coarse condition is not what forces those two useful marks.

The director independently checked all 19,999 odd inputs 3 through 39,999 for the coarse at-most-one condition in their relevant supports, together with the exact product condition on 52 eligible cut sets found among 192 strictly primitive abundant odd inputs through 400,000. The two-direction normalized inequality was tested in 33 actual core-relative cases. [Code](multi-cut-controls.py) · [Receipt](multi-cut-controls.out)

Credit Pascal for the original deletion identity and exact overlap reduction, the first-abundance specialist for the forcing criterion and exact controls, and the director for the simultaneous product relation. The specialist independently verified the product relation, its strict threshold, and the at-most-one corollary. [Independent audit](../first-abundance/simultaneous-power-cut-limitation-audit.md). The exact target is still unresolved.
