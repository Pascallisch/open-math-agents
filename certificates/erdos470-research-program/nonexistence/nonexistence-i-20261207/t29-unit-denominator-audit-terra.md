# T29: unit characters and forced denominators

Nonexistence I independent audit, 7 December 2026. This checks the director's broad synthesis of Thing 2's full-exception T29 work. The bounded script `check-t29-forced-denominator-terra.py` is an independent replay of four small exact controls, not a rank census. No prime list or exponent cap is assumed in the theorem below.

For odd prime ℓ and nonzero rational x, write u_ℓ(x)=x/ℓ^{v_ℓ(x)}, reduced modulo ℓ. If m is odd and every exponent a in p^a||m is divisible by ℓ−1, then

    u_ℓ(I(m)) ≡ ∏_{p^a||m, p≡1 (mod ℓ)} u_ℓ(a+1) (mod ℓ).    (1)

Indeed, for p=ℓ the stripped factor is 1 mod ℓ. For p∤ℓ with p≠1 mod ℓ, a+1≡1 mod ℓ−1 makes σ(p^a)≡1 and p^a≡1 mod ℓ. For p≡1 mod ℓ, LTE gives v_ℓσ(p^a)=v_ℓ(a+1) and the stripped geometric sum is u_ℓ(a+1) mod ℓ; the denominator is 1 mod ℓ. One can check the unit statement by factoring a+1=ℓ^v u and iterating S_{ℓ−1}(1+t)/ℓ≡1 mod ℓ for ℓ|t.

At ℓ=3 every odd square meets the height condition. A unit ratio u_3(I(m))≡−1 therefore forces an odd number of bases p≡1 mod3 with u_3(a+1)≡−1 mod3. No other prime residue or rank is restricted by this parity statement.

Now suppose every exponent has the special form a=ℓ^j−1, j≥1. Each σ(p^a) is odd. For any of its odd prime factors q≠ℓ, either p≡1 mod q, which would force q|ℓ^j and is impossible, or ord_q(p)>1 divides ℓ^j; consequently q≡1 mod ℓ. Also v_ℓσ(p^a)=j exactly when p≡1 mod ℓ, and is zero otherwise, including p=ℓ.

## Exact denominator recursion

Fix reduced α=A/B∈(1,3), and fix c=v_ℓ(m). The prescribed c must be zero or ℓ^j−1. If A is even there is no solution, since m is an odd square and σ(m) is odd; in particular the integer ratio 2 is impossible.

For every input prime p≠ℓ with p≠1 mod ℓ, no σ-factor can supply p. Thus its input exponent is exactly v_p(B)−v_p(A)>0, and these blocks are all recovered from the finite factorization of B; each recovered exponent must itself be ℓ^j−1. Include the fixed ℓ-block if c>0, form their product F, and set

    α'=α/I(F),    K=c+v_ℓ(A)−v_ℓ(B).

All as-yet-unrecovered bases are 1 mod ℓ, and their positive j-values sum to K. If K<0, there is no completion. If K=0, the only possible completion is empty, which succeeds exactly when α'=1.

For K>0, the remaining product is a nontrivial odd square R with 1<I(R)=α'<3. Its reduced denominator is greater than one: if I(R) were an integer, its odd numerator would make it an odd integer in (1,3), impossible. Every denominator prime of I(R) must divide R, because I(R)=σ(R)/R. Deterministically choose the smallest denominator prime p≡1 mod ℓ, require it to be fresh, and branch over 1≤j≤K by assigning p^{ℓ^j−1}; divide α' by that block index and subtract j from K. Any noneligible denominator prime or repeated required input makes the branch impossible. Repeat until K=0, accepting only residual 1. Each complete branch corresponds to a composition of the original K, and each composition fixes the successive bases deterministically. Hence there are at most 2^(K−1) candidate branches when K≥1, and at most one when K=0. The procedure is exact once the encountered integer denominators are factored; it places no a priori bound on their prime sizes or on support away from ℓ.

The α<3 restriction matters to the empty-residual argument. Neither (1) nor the recursion itself asserts an actual odd weird or perfect number. The targeted replay checks α=7657/3675 at ℓ=3,c=2 (recovering 3²·5²·7²), a K=0 example, the impossible integer 2, and a mixed ℓ=5 example.
