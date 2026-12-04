# Prime successors improve the primitive output bound at arbitrary excess

Let N be an odd integer with σ(N)>2N and every proper divisor deficient. Write E=σ(N)−2N. Fix k≥3 and let r be any odd prime with r^k|σ(N). Independently of E, the size of r, the rank and all input powers,

    N ≫_k r^(k+1/(2^k−1)).

A stronger exponent is described below. This result rests on the director/Team Nonexistence primitive saturation inequality, and on the literature scout’s identification of the last-denominator loss and near-perfect-cofactor alternative. The new arithmetic ingredient is the absence of exponent eight at small residual multipliers.

If r^{k+1}|σ(N), the conclusion is immediate since σ(N)<3N. For exact valuation k write σ(N)=r^k B and list the m suppliers P_i=q_i^{e_i} in increasing base order, with h their unitary complement. If m<k, [the prior uniform result](output-prime-powers.md) gives r≪_k B^(2^m), as required. Hence take m=k; each F_i=σ(P_i)=s_i r, and hΠs_i≤B.

For precision, write D_i=hΠ_{j≤i}(q_j−1). For each i the index A_i=I(h)Π_{j≤i}q_j/(q_j−1) is rational of denominator at most D_i and is unequal to 2: the last selected prime divides its unsimplified numerator but not 2D_i; at i=0, h is deficient. The finite-power loss for any selected block is ≤1/(2r). The remaining prime factors affect the index by O_k(1/q_(i+1)), and the primitive deletion inequality gives E/N<2/(r−1). Therefore min(r,q_(i+1))≪_k D_i, taking q_(m+1)=∞. An early stop at i<m implies r≪_m B^(2^(m−1)); otherwise q_i≪D_(i−1), D_i≪D_(i−1)², r≪D_m. In particular each q_i≪h^(2^(i−1)). If q_1≤K·max s_i, then r≪_(m,K) (h q_1)^(2^(m−1))≪_(m,K) B^(2^(m−1)), since h max s_i≤B. Below one can thus assume, for any fixed K, that all q_i>K max s_i and q_i=o(r), after absorbing a case satisfying the desired bound. Formal asymptotic statements may equivalently be read along a sequence where r/B^γ→∞ for γ≥2^(m−1).

Every successor e_i+1 is an odd prime. In fact if it is composite, factor the geometric sum into a proper length sum and its complementary sum at a higher power; both exceed s_i since each is ≥q_i+1. Both would need to contain r, impossible in s_i r because r∤s_i. Length two would imply q_i=s_i r−1 contrary to q_i=o(r). There is also no repeated prime length: if ℓ=e_i+1=e_j+1 then each base has order ℓ modulo r (r exceeds ℓ since B<r, F_i<r² and ℓ≤1+2log_3 r). Thus q_j≡q_i^u mod r. For 1≤u≤ℓ−2, q_i^u<r, since q_i^(ℓ−1)<s_i r and q_i>s_i. Equality of the resulting prime bases is impossible. If u=ℓ−1 and ℓ≥5, both have square below r, so their product cannot be 1 mod r. At ℓ=3 their sum is −1 mod r and each is o(r), also impossible. Only the prime-successor property is needed for the exponent estimate.

Here is a short proof of the initial bound at all m≥3. If r/B^(2^m−1) tends to infinity, then e_i≥2^(m−i+1), since r≤(3/2)q_i^e_i, q_i≪B^(2^(i−1)), and e_i is even. At i=m−2 increase 8 to 10, since 8+1 is not prime. Hence Σ1/e_i ≤1−2^(−m)−1/40. Yet

    r ≪_m D_m ≤ h Π(s_i r)^(1/e_i) ≤ B r^(Σ1/e_i).

This yields 1≪B r^(−2^(−m)−1/40), a contradiction because 2^(−m)+1/40>1/(2^m−1) for every m≥3. No restriction on E entered.

## Sharper constants from backward comparison

Set β=log_r B. Uniformly in the varying exponents, q_i^e_i≤s_i r≤(3/2)q_i^e_i. Define S_i=β+Σ_{j≤i}1/e_j. The bounds hΠ_{j<i}q_j≤B r^(Σ_{j<i}1/e_j), q_i≪D_(i−1), and r≪D_m imply

    S_m ≥1−O_m(1/log r),     S_(i−1) ≥1/e_i−O_m(1/log r).

When S_i≥a−O_m(1/log r), one gets S_(i−1)≥f(a)−O_m(1/log r), where f(a) is the minimum over positive even e with e+1 prime of max{1/e,a−1/e}. This minimum uses the nearest permissible denominators on the two sides of 2/a, which can be found by finite exact search. Also f(a)≥a/2. Starting at 1 the first five values are 1/2, 1/4, 3/20, 1/12, 1/22. Thus at exact k=m the power r≪_m B^γ holds with γ=(20/3)·2^(m−3) for m≥3, γ=12·2^(m−4) for m≥4, and γ=22·2^(m−5) for m≥5. These values exceed 2^(m−1), so the discarded early-stop cases are covered. For m<k the prior exponent 2^m≤2^(k−1) also suffices. Consequently the same bounds with m replaced by k yield N≫_k r^(k+1/γ). The exact recursion gives γ=max{2^(k−1),1/f^k(1)}.

## The one- and two-supplier boundary

The preceding proof at k=m=2 with r/B³→∞ would force e₁≥4, e₂≥2. If e₁≥6 or e₂≥4 then Σ1/e_i≤2/3, already excluded by r≪B r^(Σ1/e_i). Thus only exponents (4,2) remain, at increasing prime bases q<p. Writing tΦ₃(p)=sΦ₅(q), the multipliers s,t cannot have square product in this exception. If st were a square, the difference of two integer squares would be

    (4√(st)(2p+1))²−[s(8q²+4q+3)]² = s²(40q+55)−48st.

Its absolute value is O(s²q+st)=o(s q²) when q/max(s,t)→∞, below the distance from the latter square to either adjacent square. Equality would force 40q+55=48t/s, also impossible. No conclusion is asserted for a varying nonsquare product. With only one supplier, a genuine primitive control has an output prime over twenty times √N; see [its exact arithmetic](output-prime-nearperfect.md).

The sender of the new prime-successor and backward-comparison deductions is Team Nonexistence. Computable constants are enough for the displayed inequalities; no odd weird input or unconditional resolution of 470(i) follows.

## The variable-excess two-supplier improvement

The fourth- and second-power exception above is now closed, and the sixth- and second-power row closes at the next threshold. Precisely, for k=2 and every primitive odd abundant N,

    r≪B^(8/3),    N≫r^(19/8).

The same comparison applies to the terminal pair of an arbitrary number of suppliers each with v_r=1. Work in the exceptional case q₁/max s_i→∞ above (all discarded inputs satisfy r≪B^(2^(m−1))). For earlier saturated indices define H=hΠ_{i≤m−2}(q_i−1), W=σ(h)Π_{i≤m−2}q_i; when m=2 these are h and σ(h). Let the ordered last bases be q<p. Their even exponents are distinct, and the smaller base has the larger exponent: the opposite ordering, by evenness, would imply p^(e_q+2)≤s_p r≤(3/2)s_p q^e_q, impossible as s_p<q. If the final exponent is at least four, then the sum of reciprocals of the last two exponents is at most 1/2. If the smaller base has exponent at least ten, it is at most 3/5. In either case r≪Hqp≤HST r^(3/5) with S=F_q/r, T=F_p/r. It remains to handle q^(2j),p² for j=2,3.

Set d=2H−W, a=dq−2H, Δ=Wqp−2H(q−1)(p−1). Then

    ap=(dq−a)(q−1)−Δ=:A(q).

The fully saturated index exceeds two, giving Δ>0. Its difference from I(N) is O_m(1/(r q₁)), and a deletion gives E/N<2/(r max(S,T)−1). Thus Δ≪Hqp/(r max(S,T)). Since p²≈Tr, this is O(Hq/p), and Δ=o(Hq). The identity a p=2H(q−1)−Δ now implies 0<a≈Hq/p and 0<d=(2H+a)/q≈H/q. All constants can be chosen independently of the input rank when the number of suppliers is fixed. The exact strictly positive geometric sums give the integral polynomial with root q

    V(X)=S[A(X)²+a A(X)+a²]−T a² Φ_(2j+1)(X).

Here Φ means the geometric sum of length 2j+1 (the length is prime in the exceptional cases under study). Importantly, V(0), V(1) are small without needing d small. They are divisible by q and q−1 respectively. Writing R=HST, their absolute values are O_j((S+T)(a+Δ)²)≪_j R²q²/r, using p²≈Tr and S,T≥1. The first power of q in this bound can be removed for large q exactly when R²q/r is small. Since q≪(Sr)^(1/(2j)), one must keep the S factors when applying this estimate: in full detail

    (S+T)(a+Δ)²/q ≪ H²(S+T)q/(Tr)
                        ≤ R² r^(−1+1/(2j)) · (S+T)S^(1/(2j))/(S²T³)
                        ≤ 2 R² r^(−1+1/(2j)).

Therefore r≫_j R^(4j/(2j−1)) makes both residues zero, and gives

    Δ²−3aΔ+3a²=(T/S)a²,
    Δ²−aΔ+a²=(2j+1)(T/S)a².

Subtract to get Δ/a=1+jT/S. Substitution gives j²(T/S)²−(j+1)(T/S)+1=0, of negative discriminant for j≥2. This contradiction is the director's two-congruence proof. For the two actual values j=2,3 its thresholds are 8/3 and 12/5. At m=2 this rules out r/B^(8/3) tending to infinity. For m≥3 the same argument gives R≫r^(3/8), since if neither power pair is exceptional then R≫r^(2/5). As R≤B r^(Σ_{i≤m−2}1/e_i), use the previous backward recurrence starting at 3/8 for the last two coordinates. Combine with the early denominator bound and all fewer-supplier cases as above.

Team Nonexistence initially closed the quartic by bounding all coefficients of V(X) by o(q) and applying the irreducibility of Φ₅′, and the sextic by using its first two coefficients and an elementary square-gap argument. Team Existence independently verified the first proof. The director and Team Nonexistence independently found V(0)=0 in the sixth-power case. The director's separate evaluation at X=1 gives the shorter proof recorded here and removes the square-gap argument throughout.
