# Audit of C231 3-adic lifts and finite output screens

The construction in `sparse-231-three-adic-lifts.md` checks out, with these explicit units and scopes. The output-prime splitting statement concerns every odd ℓ dividing σ(x²), not automatically every prime dividing σ(t); the latter also requires the r+1 factors to split. Exact equality, abundance and weirdness are not established.

Set S=σ(x²), A=64S−77x², B=1−64S. Modulo 7 and 11, A=64S, which is nonzero: the construction ensures S≠0 at each. Thus the target equation fixes r+1≡(64S)⁻¹ modulo each, hence r+1 is nonzero there. To apply Dirichlet one also needs r itself nonzero, equivalent to 64S≠1. Modulo 7 this requires S≠1; modulo 11 it requires S≠5. The stated initial choices enforce both, and every added square base q≡−1 mod1155 preserves them. For the example, r≡4 mod11 and r≡S⁻¹−1 mod7. The residue r≡1 mod5 makes the equation valid for both listed (S,x²) residue pairs. The choice t≡123 mod512 fixes r≡3 mod8, so ν₂(r+1)=2 and 64(r+1)S≡77t+1 mod512. The 3-adic coefficient A is a unit, and n≥j+1 enforces the exact valuation. Input, output and listed small moduli are disjoint after extracting 3 from S, because gcd(x,S)=1 and 5,7,11∤S. All CRT residues for r are units. The original script was rerun and reproduces its printed j=1 example exactly.

## Any prescribed finite inert screen

Fix any finite set F of odd primes ℓ∤77 for which (77/ℓ)=−1. In the existing construction one can additionally ensure ℓ∤r+1 for every ℓ in F, with no change to j≥1, n≥j+1, or the prescribed finite number of extra square bases:

* For ℓ|S/3^j, the existing residue is r≡−(77x²)⁻¹ modℓ. Thus r+1 can vanish only if 77x²≡1 modℓ, impossible when (77/ℓ)=−1.
* For ℓ|x, r≡1 modℓ; and the existing conditions give r≡1 mod3 and 5. In each case ℓ∤r+1.
* For any remaining ℓ in F impose r≡1 modℓ. This is a unit and adds no CRT conflict.

The ramified primes 7 and 11 are avoided by the displayed equations too; they are not members of F because their symbols are zero. The residue conditions force 2 to divide r+1 with valuation exactly 2. They may also force a split prime ℓ|S/3^j to divide r+1 when 77x²≡1 modℓ; this creates no conflict with the inert screen. The construction does not assert that r+1 has no other inert prime factor: a finite screen cannot impose that global property merely by the above CRT argument. The inert classification uses (−77r/ℓ)=(77/ℓ) for ℓ|r+1 and ℓ∤77, and remains necessary at arbitrary exponent in the singleton-kernel equation.

For an independent finite control, run `python -BI c231-finite-inert-audit.py`. It uses x=43, j=1, n=4 and separately constructs a prime r=547335928181504851 satisfying all previous local conditions while excluding the inert primes 31, 47 and 467 from r+1. It checks prime r, CRT target, gcd, valuations and the 631 split; it does not verify or claim the exact cofactor equation.
