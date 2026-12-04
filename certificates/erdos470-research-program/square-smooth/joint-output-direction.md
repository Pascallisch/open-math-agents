# Concentration in a common direction across divisor-sum blocks

Let N be odd and weird, E=σ(N)−2N>0. Fix an integer b with at least one odd prime divisor. For every exact input prime power pᵉ∥N write F=σ(pᵉ)=bᵃd with a the largest integer for which bᵃ divides F. Put J=Σa, S=∏d, T=Jlog₂b, B=log₂(2S), L=log₂(2ES). Thus σ(N)=bᴶS. The residual S need not be coprime to b.

1. If all prime divisors of b are in a fixed finite set P, then T≪_P LB. The constant is effective and uniform over b, including all its exponents.
2. If a fixed prime ℓ accounts for a positive fraction η of b's logarithm, meaning v_ℓ(b)logℓ≥ηlog b, then T≪_{ℓ,η}L² independently of the entire remaining prime support. This includes ℓ=2 provided b has an odd divisor.

These are joint statements about the valuations within the individual inputs. For example, suppose σ(N)=6^k. The two total exponents match. Write U=k−Σ_{pᵉ∥N}min(v₂σ(pᵉ),v₃σ(pᵉ)). Then S=6ᵁ at b=6 and k−U≪(log(2E)+U)(1+U). At fixed E, U≫√k for large k. An actual positive-excess control is N=3·5·7·11·17·8747=171747345, with σ(N)=6¹¹ and E=19302366, while the locally paired exponent is five. The five-prime divisor 19635 is semiperfect. The control illustrates that perfect-power total output is possible and differs from a common direction in every block.

**Large exponents.** Only inputs with a>0 need be charged. Their input prime p divides F−1, so p∤b. If P fixed, summing the order/LTE bounds from the [odd-prime theorem](../binary-output/odd-prime.md) over P, including 2^v₂F≤(p+1)(e+1), gives

    a log b ≪_P log p + log(e+1).

Indeed a v_q(b)≤v_q(F) at each q|b. Under the alternative share hypothesis use just a log b≤η⁻¹v_ℓ(F)logℓ and the same order bound at ℓ. In either case sufficiently large e, with threshold depending only on the indicated parameters, gives a log b≤(e/2)log p. Since F≥pᵉ we obtain bᵃ≤d, charging the total of these blocks by log S.

**Bounded exponents and nonzero approximations.** Now e is bounded. Put A=a log₂b and D=log₂d. Choose 1≤m≤2e, k≥0 with |mJ−ka|≤a/(2e). As bᴶS≡E mod p and bᵃd≡1 mod p, the input p divides

    Z=b^max(mJ−ka,0) Sᵐ − b^max(ka−mJ,0) Eᵐdᵏ.

For Z≠0, the same height estimate from the odd-prime proof yields A≪L+√(TD), with constant depending only on the exponent cutoff. Costs at d>1 total O(LB+B√T). For d=1 there are at most O(L) choices of a per fixed e. Each determines at most one input prime, hence O(L²) suffices for assertion 2. At fixed P and e≥2 the earlier effective finite-support argument bounds the sum of all pure-block logs by a P-dependent constant. Pure linear blocks give p=bᵃ−1 and primality forces a=1 because b>2, so at most one contributes O(L) in the ordinary branch.

**Exact equalities.** If Z=0 then X=σ(N)/E and F obey Xᵐ=Fᵏ, k>0. Thus X is an integer. Fix any odd ℓ|b once; at any such equality ℓ|X and T₀=v_ℓ(X)>0. For p|X−1, LTE and v_p(F−1)=1 give

    v_p(X−1)=1+v_p(k)−v_p(m)=1+v_p(T₀)−v_p(v_ℓ(F)),

since mT₀=k v_ℓ(F). If p∤X−1 then e=v_p(E) directly from 2N=E(X−1). Consequently p^(e−1)|E T₀ throughout the equality branch. Distinct p at e≥2 cost O(log(2ET₀)) jointly. Here T₀≤T+log₂ S, since X≤σ(N). When e=1 all exact-equality values p+1 must equal the primitive integer whose powers include both X and F; it exceeds two because ℓ divides it. Thus only one such input can occur. Writing X=(p+1)^t, t=1 would force E even and E/2 perfect as in the single-prime proof, giving a semiperfect N. Hence its A≤(T+log₂ S)/2.

Adding, absorbing B√T and log(2+T) into a small fixed fraction of T, and using B≤L gives the asserted inequalities. In particular they are uniform over the moving b in their respective hypotheses and require no global coprimality condition. The director supplied the initial binary approximation approach; this team supplied the joint formulation, bounded-degree input approximation and exact input valuation.

If S=1 in assertion 1, all blocks are powers of b. At most one linear input is possible, since bᵃ−1 is composite for a>1. An abundant N needs at least two prime inputs, hence some nonlinear F from a fixed effective finite set. Since b divides this F, only finitely many b occur. All allowable abundant N in this exact common-direction case are effectively finite irrespective of E.

The director checked both uniformity statements, the bounded exponent estimates, the exceptional valuation argument and the positive control. [Exact control](joint_control.py) · [Receipt](joint-control.txt)
