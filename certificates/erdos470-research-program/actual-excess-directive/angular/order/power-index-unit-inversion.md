# A unit identity for all odd squares and a reconstruction with unrestricted prime heights

For a nonzero rational z write u_ℓ(z)=z/ℓ^{v_ℓ(z)}, with its residue interpreted in the field of ℓ elements. Write I(m)=σ(m)/m. The following identity generalizes the [fixed exceptional-block observation of Thing 2 and the Dreamer](https://github.com/Pascallisch/open-math-agents/commit/c29158f56f5b82f286f336ee29007c88a6df283e). Earlier work of the team [used the unit-one case at excess six](../../../nonexistence/compare-cross-blocks.md).

Let ℓ be any odd prime. If each full exponent a of m is divisible by ℓ−1, then

    u_ℓ(I(m)) ≡ ∏_{p^a||m, p≡1 mod ℓ} u_ℓ(a+1)    (mod ℓ).

The unit of m itself is 1 modulo ℓ by Fermat. At p=ℓ the geometric sum is 1 modulo ℓ. At p outside 0,1 modulo ℓ the geometric sum is again 1 since p^a≡1. At p≡1 write a+1=ℓ^j t with ℓ∤t. The length-t geometric sum is congruent to t. Factor the remaining quotient into j length-ℓ geometric sums evaluated at successive powers of p^t. Each such sum is ℓ modulo ℓ² by the binomial theorem since ℓ is odd and the base is 1 modulo ℓ. Their ℓ-adic unit is therefore 1. This proves the formula including its valuation.

In particular **every odd square m** with u₃(I(m))≡2 mod 3 has an odd number of full prime blocks p^a with both p≡1 mod 3 and

    a+1 = 3^j(6k+5),     j,k≥0.

This conclusion has no rank or height restriction and permits arbitrary other even exponents. In the negative-unit branch of the cubic-square reduction it forces a block whose exponent is at least four, while excluding *all* mixtures of the exponents 2,8,26,80,… on that branch. The one-quartic sign test of T29 is recovered when the only possible exponents are 2 and 4. This is a condition on the same cofactor and its prescribed abundancy; it does not force every odd weird number into this branch.

## Finite inversion when every successor exponent is a power of ℓ

Let α=A/B be a reduced rational in (1,3), and seek odd m of abundancy α having every full exponent of the shape ℓ^j−1, j≥1. Fix only the height c=v_ℓ(m), allowing zero or a height of that shape. Then there is a complete finite inversion at this α,c, **without any bound on the number, sizes or exponent menu of the other prime factors**.

For any p^a at such a height the geometric sum factors into Φ_{ℓ^i}(p) for 1≤i≤j. Any prime divisor r other than ℓ has order a positive power of ℓ: the order divides ℓ^j, and order 1 would force σ(p^a)≡ℓ^j mod r. Thus r≡1 mod ℓ. Also v_ℓ(σ(p^a)) is j exactly if p≡1 mod ℓ and zero otherwise. Consequently, for every prime r≠ℓ with r not congruent to 1 mod ℓ,

    v_r(m)=v_r(B)−v_r(A).

These forced exponents must be nonnegative and, when positive, must qualify. This determines all such bases, since only primes of AB can give a nonzero answer. Reject an even numerator or denominator since m is an odd square. Remove all forced blocks, including the specified ℓ-block. On the remaining primes p≡1 mod ℓ the exact budget is

    Σ j_p = K = c+v_ℓ(A)−v_ℓ(B).

A negative K rejects the input. The unit of α must be 1 modulo ℓ by the identity above. Take the least prime of the residual reduced denominator. As in [the general denominator reconstruction](unknown-exception-denominator.md), every nonempty residual tail must have noninteger index, since it is an odd square with index below 3. Thus this prime is required; reject a reused or ineligible base. Given a proposed j from 1 to the unspent K, the height and next ratio are fully determined. Accept precisely when the ratio reaches 1 with K fully spent. There are at most 2^(K−1) successful reconstructions if K≥1, since each has a distinct ordered composition of K. At K=0 the residual ratio must already be 1. This gives finiteness even when the original permissible set of heights at each nondistinguished prime is infinite.

There is an unconditional finite branch when c was not specified. Remove just the forced r-blocks outside ℓ and 1 modulo ℓ, with product W, and write α/I(W)=A'/B' in lowest terms. If 1≤A'/B'<ℓ/(ℓ−1), then I(ℓ^c)≤A'/B' implies

    ℓ^c ≤ B'/[ℓ B'−(ℓ−1)A'].

All c are then effectively enumerable. With a larger remaining ratio, the unrestricted height at the single distinguished prime ℓ is an open parameter. No bound on it follows here.

The director derived the general unit identity and this reconstruction from the incoming T29 square-tail work and the [denominator path](unknown-exception-denominator.md). The prime-order and lifting calculations are classical; the earlier unit-one specialization is credited above. Terra Nonexistence I separately verified the general formula, the finite composition argument and its domain. No computation or proof of Erdős 470(i) is implied by local unit compatibility.

[Independent proof and exact small controls](../../../nonexistence/nonexistence-i-20261207/t29-unit-denominator-audit-terra.md) cover empty residuals, unsupported heights at ℓ and reconstruction beyond the ratio 2.
