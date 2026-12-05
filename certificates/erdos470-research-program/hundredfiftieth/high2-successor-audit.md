# Audit of the high-2 successor obstruction

Assume 8633V−8064σ(V)=1, gcd(V,906465)=1, and V=r^a W² with r prime, a odd, gcd(r,W)=1. The earlier kernel audit gives r≡1 mod8 and gcd(8633,σ(V))=1. Put s=ν₂(a+1). For 1≤j≤s, the odd integer

    W_j=(r^{2^{j−1}}+1)/2

divides σ(r^a), hence σ(V). Since 8633r is a quadratic residue at every odd prime divisor of σ(V), (8633r/W_j)=1. Moreover W_j≡1 mod4 and W_j≡2⁻¹ mod r, so reciprocity and r≡1 mod8 give (r/W_j)=(2/r)=1. Thus (8633/W_j)=1, and, since 89≡97≡1 mod4 and W_j is coprime to 8633,

    (W_j/89)(W_j/97)=1.                                      (1)

For j≥6, z=r^{2^{j−1}} mod97 has order dividing 3. Its (1+z)/2 is a square: the nontrivial cube-root case uses 1+z=−z² and both −1 and 2 are squares modulo 97. At 89 the same powers lie in the order-11 subgroup. If the 11-component of r is nontrivial, consecutive squarings run through the ten nontrivial order-11 elements and the signs of (1+z)/2 are cyclically −+++−−+++−. There is no run of four plus signs. Hence s≥9 and (1) force r⁸≡1 mod89. If r≠1 mod89, the order of r divides 8 and 2^s|a+1, so 89|σ(r^a), impossible. Therefore r≡1 mod89, and the same coprimality gives 89∤a+1.

With r≡1 mod89, every W_j is 1 mod89. If the multiplicative order of r mod97 has nontrivial 2-part, choose j within the first five levels to make its power either −1 (contradicting gcd(97,σ(V))=1) or a primitive sixth root 36 or 62. Their respective halves are 67 and 80, both nonsquares mod97, contradicting (1). Thus r³≡1 mod97. If 3|a+1 then either nontrivial order-3 class would make 97|σ(r^a), so r≡1 mod97 and 97∤a+1.

Independent finite check: evaluating (1) and the nonzero condition on all 88·96 unit residue pairs produces exactly (1,1), (1,35), (1,61) modulo (89,97) at s=9. At s=8 there are 99 pairs, including 16 distinct non-1 classes modulo 89; thus s≥9 is sharp for this W_j-only finite signature test. This does not imply the surviving pairs are realizable by an exact precursor. All statements require the unique odd-exponent kernel hypothesis and s≥9.

## Exact output-sign suppliers

Reduction of the exact equation modulo 89 and 97 gives σ(V)≡28 mod89 and σ(V)≡82 mod97; both are nonsquares. All individual block sigma values are units at these moduli. In the surviving nontrivial order-3 cases r≡35 or 61 mod97, 3∤m=a+1 and the exceptional block sigma is 1 or 1+r∈{36,62}, all squares mod97. Hence an odd number of the even-exponent blocks must supply a nonsquare there.

If additionally m=2^s, then at 89 the exceptional block sigma is m (since r≡1 mod89), and at 97 it is either m or one of the square values just listed. Both 89 and 97 have (2/p)=1. Thus the exceptional block is square at both moduli, and at each modulus an odd number of even-exponent blocks must supply the negative sign. The two supplying sets may overlap; no assertion of two distinct supplier blocks follows. Without the pure-power hypothesis, if r≡1 mod97 the exceptional block may itself be nonsquare there.
