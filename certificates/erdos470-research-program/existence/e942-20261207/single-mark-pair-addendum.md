# Two single-mark gaps suffice at arbitrary positive slopes

Fix positive integers \(a,b,c\) and distinct primes \(p,q\). Consider every solution
\[
 a\sigma(N)=bN+c,\qquad N=u v T,\quad u=p^e,\quad v=q^f,\quad e,f\ge1,\quad (T,pq)=1 .
\]
Write \(k_p=p\,a\sigma(vT)-b(p-1)vT,\ k_q=q\,a\sigma(uT)-b(q-1)uT\) for the two single-mark gaps, and \(d=pq\,a\sigma(T)-b(p-1)(q-1)T\) for the two-mark gap. They are positive integers. Fix a finite prime set \(S\); a positive integer is \(S\)-smooth when all its prime divisors belong to \(S\).

Each of the following two hypotheses, on its own, allows only finitely many \(N\), with no size, rank or height restriction.

1. **Two single-mark gaps.** Both \(k_p,k_q\) are \(S\)-smooth. The two-mark gap \(d\) is unrestricted.
2. **The smaller marked power.** The two-mark gap \(d\) and one single-mark gap are \(S\)-smooth: take \(k_p\) if \(pu<qv\), and \(k_q\) if \(qv<pu\). The unused single-mark gap is unrestricted. The two powers cannot be equal because their prime bases are distinct.

The statements apply in particular at the E942 coefficients and marks. They are qualitative finiteness theorems; no explicit input bounds or enumeration of exceptional solutions are given. This addendum leaves the [original linked-gap proof](joint-smooth-marked-gaps.md) unchanged. Its Evertse–Schlickewei–Schmidt citation and treatment of nondegenerate block ratios are used below. [Original S-unit theorem, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2)

## Two single-mark gaps without \(d\)

The two single-mark recovery equations are
\[
 b(p-1)vT=(pu-1)k_p-cp(p-1),\qquad
 b(q-1)uT=(qv-1)k_q-cq(q-1).
\]
Equating the implied values of \(b(p-1)(q-1)uvT\) gives
\[
 (q-1)k_pu(pu-1)-(p-1)k_qv(qv-1)
   =c(p-1)(q-1)(pu-qv).
\]
Move the right side to the left. The three terms involving \(u\) only and \(k_p\) are
\[
 p(q-1)k_pu^2,\quad -(q-1)k_pu,\quad -cp(p-1)(q-1)u .
\]
Their sum is \(b(p-1)(q-1)uvT>0\). Their only positive term strictly exceeds the sum of the absolute values of the two negative terms. Thus no nonempty subset within this side can sum to zero. On the \(v,k_q\) side the signs are reversed and its only negative term strictly dominates. No nonempty subset of that side alone sums to zero either.

Partition this signed six-term equation into minimal nonempty zero sums. Every block must meet both sides. Consider a block containing the term proportional to \(u\), then normalize the block by that term. The resulting unit equation has no vanishing subsum, so for each chosen partition the ratios of its other monomials to \(u\) take only finitely many values by Evertse–Schlickewei–Schmidt. A two-term zero sum directly fixes its sole ratio. The monomials are in the finitely generated group of rational \(S\cup\{p,q\}\)-units. There are only finitely many partitions, and at least one ratio in this block is of the form
\[
 \frac{k_qv^2}{u},\qquad \frac{k_qv}{u},\qquad \frac{v}{u}.
\]
Every listed ratio has \(q\)-adic valuation at least \(f\), since \(k_q\) is an integer and \(q\nmid u\). This bounds \(f\) on the full solution set, without giving the bound numerically. Applying the same argument to the block containing the term proportional to \(v\) bounds \(e\) by \(p\)-adic valuation. The two blocks may coincide.

For fixed \(u,v\) the displayed identity is an affine equation in the two units \(k_p,k_q\). Its constant \(c(p-1)(q-1)(pu-qv)\) is nonzero because distinct positive powers of \(p\) and \(q\) cannot agree. After normalization it is a nondegenerate two-variable unit equation. Thus \(k_p,k_q\) have finitely many values; either recovery equation fixes \(T\). This proves the first assertion.

## The resonance signs and the smaller marked power

For the ordered pair \(p,q\), the preceding original theorem proves finiteness when \(k_p,d\) are \(S\)-smooth except possibly on
\[
 k_p(qv-1)=cp(p-1).
\]
Substitution in the first recovery equation gives
\[
 b(p-1)vT=k_p(pu-qv).
\]
In particular this ordered resonance requires \(pu>qv\). Reversing the marks shows that the opposite resonance requires \(qv>pu\); no genuine solution satisfies both. In the \(pu<qv\) half, requiring just \(k_p,d\) to be \(S\)-smooth puts every solution in the finite nonresonant set for that ordering. Use \(k_q,d\) in the other half. Their union is finite, proving the second assertion. Requiring all three gaps to be \(S\)-smooth implies either hypothesis.

The director also derived exact necessary valuations on the ordered resonance. The integer \(pu-qv\) is a unit at both \(p\) and \(q\), because \(p\ne q,\ e,f\ge1\). From the last displayed identity, \(v_p(k_p)=v_p(b)\) and \(v_q(k_p)=v_q(b)+v_q(p-1)+f\). Applying the ordered resonance to the same valuations yields
\[
 f=v_q(c)-v_q(b)>0,\qquad
 v_p(b)+v_p(qv-1)=1+v_p(c).
\]
Consequently \(q\nmid c/\gcd(b,c)\) by itself excludes the ordered resonance on genuine solutions. This test does not require either gap to be smooth.

**Authorship.** The director supplied the two resonance valuations, the use of both orders for unconditional three-gap finiteness, and the sharpened choice of the gap at the smaller marked power. The Existence lead independently checked the valuations, proved the positivity comparison that separates the two resonances, and derived the six-term argument for the two single-mark gaps with unrestricted \(d\). External proof review is pending.

The companion program checks each identity, absence of a vanishing one-sided subsum, and exact recovery on genuine induced divisor-sum examples at several slopes. It also gives a genuine positive resonance example. [Source](single-mark-pair-controls.py) · [Receipt](single-mark-pair-controls.out)
