# Exact E=6 restrictions when 9 divides N

Assume odd N, σ(N)=2N+6, and 9|N. Then v₃σ(N)=1 and σ(N)/3≡2 mod3. There is one 3-carrier block q^a. Let B be the number of other blocks ℓ^b with ℓ≡1 mod3 and b≡1 mod3. Noncarriers with ℓ≡−1 mod3 have even exponents and their divisor sums are 1 mod3; noncarriers with ℓ≡1 mod3 contribute −1 exactly when counted by B. The 3-block also contributes 1 mod3. Therefore

    σ(q^a)/3 ≡ (−1)^(B+1) (mod 3).

If q≡1 mod3, the carrier condition is v₃(a+1)=1 and σ(q^a)/3≡(a+1)/3 mod3. If q≡−1 mod3, a is odd; with t=(a+1)/2, u=v₃(q+1), v=v₃(t), one has u+v=1 and σ(q^a)/3≡[(q+1)/3^u][t/3^v] mod3. These normalized congruences follow by factoring the geometric sum and applying the unit form of LTE. They couple the carrier's mod9 data to all other block heights at arbitrary rank.

Write e=v₃(N)≥2. If e≡2 mod3, then 13 divides σ(3^e) and LTE gives v₁₃σ(3^e)=1+v₁₃(e+1). Thus 13^{1+v₁₃(e+1)} divides N+3, so 13∤N and N≡10 mod13. Since 10 is a square mod13, the squarefree kernel of N is a quadratic residue mod13. If there is exactly one odd-exponent prime q, it must therefore satisfy q mod13∈{1,3,4,9,10,12}. This is a necessary condition, not a contradiction or an assertion of newness beyond the general output-character identity.
