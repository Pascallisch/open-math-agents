# Higher 3-adic compatibility in the C=231 singleton lane

Consider the exact excess-six cofactor equation

  64σ(t)=77t+1,   t=r x²,   gcd(rx,1155)=1,

where r is a fresh odd prime, r∤x. Earlier necessary conditions give r≡19 mod24, σ(t) divisible by 3, t≡123 mod512, and gcd(t,σ(t))=1. A divisor q≡1 mod3 of x with 3|2ν_q(x)+1 supplies the factor 3; the conjugate q≡2 mod3 cannot supply it through an even block.

The following construction shows that **no fixed higher 3-adic valuation or precision alone can contradict the equation**, even after incorporating several coupled output conditions. For every j≥1, n≥j+1 and any prescribed number of additional square bases, there are choices of x and an odd fresh prime r such that

* ν₃(σ(t))=ν₃(77t+1)=j;
* 64σ(t)−77t−1 is divisible by 512·3^n·5·7·11·[σ(x²)/3^j];
* gcd(t,σ(t))=1, t is coprime to 1155, r≡19 mod24 and t≡123 mod512;
* every odd prime ℓ|σ(x²) satisfies (−77r/ℓ)=1.

These are local controls, not solutions. In particular, prime factors of r+1 must also satisfy the output-character condition, and the true equality is not proved. The CRT/Dirichlet proof below establishes arbitrary rank of the controls, not existence of a weird number.

## Construction and proof

Let n₀=(3^j−1)/2. Start with x=43^{n₀}; when 6|j, instead start with x=29·43^{n₀}. For S=σ(x²), LTE gives

  ν₃(σ(43^{3^j−1}))=ν₃(3^j)=j.

The optional block σ(29²)=871=13·67 is a 3-adic unit. Modulo 7 the 43-block equals 3^j. Its order is 6; without the optional block it is never 1 when 6∤j, and with the block it is 3 when 6|j. Thus S mod7 is nonzero and not 1. Modulo 11 it is 1 without the 29 block and 2 with it, hence nonzero and not 5. Modulo 5, S and x² are respectively (3,4) for j odd and (1,1) for j even. These properties remain true on adding a square base q≡−1 mod1155: σ(q²)≡1 and q²≡1 modulo 3,5,7,11.

The initial x has gcd(x,S)=1. In the optional case, σ(29²)=13·67 is coprime to 43, and 29 does not divide σ(43^{3^j−1}) because ord₂₉(43)=28 cannot divide the odd integer 3^j. To add arbitrarily many distinct square bases while keeping gcd(x,S)=1, choose each new q by CRT and Dirichlet: q≡−1 mod 1155 and modulo each existing input prime, and q≡1 modulo each existing output prime outside 1155. The input and output sets are disjoint, while 5,7,11 never divide S and 3 is handled by q≡−1 mod3. The new square output is 1 mod every old input, the new input avoids every old output, and own-block gcd is automatic. Excluding finitely many primes preserves infinitude.

Now fix such x and S=σ(x²), and put A=64S−77x², B=1−64S. Since S≡0 mod3 and x²≡1 mod3, A≡1 mod3, so r≡B A⁻¹ mod3^n uniquely solves the target congruence there and gives r≡1 mod3. Solve the same linear congruence modulo 7 and 11; the preceding residue choices guarantee the resulting r is nonzero modulo both. Set r≡1 mod5: the displayed (S,x²) residues make the exact equation hold modulo 5. Set r x²≡123 mod512; this yields r≡3 mod8, hence ν₂(r+1)=2, and makes both sides congruent modulo 512.

Write S=3^j S₀. Since gcd(S,77x)=1, impose r≡−(77x²)⁻¹ mod S₀, which makes the equation hold modulo S₀. Also impose r≡1 mod x, so no input base of x divides r+1. All these moduli are pairwise coprime after removing the 3-part from S, and each prescribed r residue is a unit. Dirichlet yields arbitrarily large primes r in the resulting CRT class. Then r∤S, x is coprime to r+1, and gcd(x,S)=1, proving gcd(t,σ(t))=1. For each ℓ|S the congruence 77r x²≡−1 modℓ gives the claimed split character. Finally, as n≥j+1, congruence modulo 3^n forces 77t+1 to have the same exact 3-adic valuation j as 64σ(t).

## Exact finite control and remaining obstruction

At j=1, n=4, take x=43 and r=3778047258451. Then

  t=6985609380875899,  σ(t)=7151843460249636,
  64σ(t)−77t−1=−80173940871467520,

and the residual is divisible by 512·81·5·7·11·631=10075000320. Both claimed 3-adic valuations equal 1, gcd(t,σ(t))=1, and the square-block output 631 splits for −77r. But

  r+1=4·467·2022509239,  (77/467)=−1,

so this input is excluded by the separate r+1 output condition. The actual N=231t is deficient, with excess −481043645228805114. The local construction therefore cannot be promoted to a witness merely by its 3-adic and square-block output properties.

Run `python3 sparse_231_three_adic_control.py` for exact primality, order, valuation, residual, gcd and inert-factor checks of this control. The all-j and arbitrary-rank assertions are the CRT/Dirichlet argument above; they are not inferred from the one example.
