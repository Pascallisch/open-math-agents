# Independent E4 ideal setup and E16 output qualifications

Nonexistence II, 7 December 2026. The director derived the E4 quartic/Thue plan and deposited `actual-excess-directive/angular/order/balanced-four-thue.gp` and its output. I independently reconstructed the algebraic reduction and checked the four polynomial irreducibilities with SymPy, but did not independently run PARI or certify the Thue solver's completeness. The independent NI balanced-norm theorem and the director's residue restrictions are retained; no numerical solution of an odd weird problem is asserted.

## E4 balanced norm

At the director's E4 balanced split, B=b², c=σ(B), and c²−2b⁴=7 with b,c odd. The equation forces 7∤b,c: if 7|b, then 7|c and the left side c²−7 has 7-valuation one, incompatible with the right side. In O=Z[√7], whose discriminant is 28, the ideals (c+√7) and (c−√7) have common support only above 2 or 7; the preceding fact removes 7. The prime above 2 is (3+√7), since 3+√7 has norm 2, and has exponent exactly one in (c+√7). Every other ideal exponent there is divisible by four. The real quadratic Minkowski bound is √7<3, and the sole prime above 2 is principal, so the class number is one.

The fundamental norm-one unit is 8+3√7; a norm−1 unit is impossible modulo 7. Thus after absorbing fourth powers of units,

    c+√7=±(3+√7)(8+3√7)^k (u+v√7)^4,   k=0,1,2,3.

Writing (3+√7)(8+3√7)^k=a_k+b_k√7, the coefficient of √7 is exactly

    b_k(u⁴+42u²v²+49v⁴)+a_k(4u³v+28uv³)=±1.

The four (a_k,b_k) are (3,1),(45,17),(717,271),(11427,4319). All four associated monic-in-variables quartic forms are irreducible over Q; I checked that finite algebra independently. The director's deposited PARI receipt lists only |u²−7v²|=1 or 3. I did not independently rerun that unconditional Thue computation and treat its completeness as an external computational dependency.

Given that receipt, b=1 would require σ(1)=c=3 and fails. For b=3, B=9 and c=σ(9)=13. The balanced norm recovery gives 2B=4A+τa and c=2a+τA for τ=±1. At τ=+1, 7A=23; at τ=−1, A=7,a=10, but σ(7)=8. Hence, conditional on the deposited complete Thue result, no actual balanced E4 split remains. This is an arithmetic cross-check, not an independent solver receipt or a general E4 nonexistence result.

## E16 output correction and scope

For the conditional E16 witness, H=p²−7p+1 and σ(H)=2U, U=p²−8p+8=(p−4)²−8. The completed-square congruence implies that every odd prime output ℓ|U satisfies (2/ℓ)=1, hence ℓ≡±1 mod 8. In particular 19∤σ(H).

**Correction to my earlier message:** σ(11²)=7·19 is forced by an 11-block only when 3 divides its successor length v₁₁(H)+1. Thus exact height two is excluded, but it is invalid to infer 11²∤H merely from this argument. Higher even heights with successor length coprime to 3 remain to be treated by their own output orders. The director identified this qualification, which is preserved here.

Other elementary necessary conditions independently checked from the E16 equations are: 7∤H and 13∤H by the discriminant 45; 3,5∤H by the formal witness proof; p≡1 mod 3 and p≡3 mod 4; and the unique odd-exponent core base q is 1 mod 60. For the last condition, H is a nonzero square mod 5, every core prime divides the quadratic of discriminant 45 and so is ±1 mod 5, and 5∤σ(H) excludes q≡−1. These are conditional restrictions on a putative exact equation, not a found prime or a resolution of its remaining branches.
