# Finiteness when all four exterior primes occur once

Director, December 8, 2026. Under Thing 2's strict primitive unitary-1155 first ordinary bridge failure with exactly four unprocessed prime powers, there are only finitely many candidates if **all four exterior exponents equal one**. The accepted core has arbitrary rank and heights within the cited rigidity hypotheses. This result covers both positive limiting ratios and ratios tending to zero. It supplies neither an explicit enumeration nor a proof that the finite set is empty. It makes no claim about other core geometries. [Four-prime ratio theorem and hypotheses](rigid-four-accumulation-slopes.md)

## Polynomial from the physical divisor sum

Use the actual Δ=E−2P, P=3L, x=P+Δ, W=3Δ+9−k and m=3h−k² from the preceding result. Write H=∏(x+c) for the three early primes and S=∏(x+c+1) for their divisor sum. Since the terminal prime t also occurs once, the physical equation and integer parameter j satisfy

    (L−1) S(t+1)−LHt = L+Δ/6,
    Wt = (L−1)W+9L(L−1)+j.

Substitute the second equality into 18W times the first, moving everything to the left. The resulting polynomial F(P,x,j) is linear in j and quadratic in P with x fixed. Its P² coefficient is ax+b with a=2m. At z=−b/a, write F(P,z,j)=U(j)P+V(j), with U,V rational affine functions of j and u the nonzero coefficient of j in U. The following data follow by polynomial multiplication.

| Early offsets | m | a | b | Unique root of U(j) |
|---|---:|---:|---:|---:|
| 2,4,8 | 50 | 100 | 419 | −55000/62217 |
| −2,2,4 | 50 | 100 | 299 | −5000/50697 |
| −2,2,8 | 146 | 292 | 635 | −42632/377397 |
| −2,4,8 | 146 | 292 | 1427 | −298424/1854729 |

The divided difference G=(F(P,x,j)−F(P,z,j))/(x−z) is a polynomial over the rationals in the three integer inputs. Hence its values lie in a lattice with a fixed denominator, including when j varies. At a physical solution it equals −(U(j)P+V(j))/(x−z).

## Limits away from zero

Suppose there is an unbounded sequence of cores. By subselection keep a single offset triple and let Δ/P tend to λ in [0,ρ], where ρ=(√37−5)/6. For λ>0 the ratio theorem gives an irrational λ and, after subselection, a single integer j≥12. U(j) is nonzero by the table. Thus G tends to −U(j)/(1+λ), an irrational number. This is impossible for a convergent sequence in a fixed rational lattice. Nonexistence I independently eliminated the second menu at all positive limiting ratios by a corrected quadratic-norm calculation. [Independent single-menu proof](../nonexistence/nonexistence-i-20261207/quadratic-slope-norm-profile-audit.md)

## Limit zero

Let θ=Δ/P→0. The earlier cubic gap ensures Δ→∞. The coefficient of j in F is −18x²Δ plus a polynomial of total degree at most two in P,x. The term independent of j is 2m xP² plus a polynomial of total degree at most two. Since x/P→1 and Δ→∞, F=0 gives jθ→m/9. Here m denotes 3h−k², exactly half the slope of the P² coefficient in the table.

Write U=uj+v. At a physical solution,

    G+U = [U(Δ−z)−V]/(x−z) → u m/9.

Indeed jθ→m/9, j/P→0 and Δ/P→0. The left side belongs to a fixed rational lattice. Convergence forces eventual equality to that limit. Consequently sufficiently late solutions would have to satisfy both F=0 and

    F₂=U(Δ−z)−V−(u m/9)(x−z)=0.

Both equations are linear in j. Form their coefficient determinant, divide its negative by ax+b, and substitute x=P+Δ. For each of the four menus, this quotient is a polynomial over the rationals that is strictly positive for P≥2, Δ≥0. An exact certificate expands it in P−2 and Δ and checks that all nonzero coefficients are positive, including the constant. Since ax+b>0, the determinant cannot vanish. This contradicts the existence of any sequence of cores in this final regime. For bounded P there are only finitely many actual shifts in the permitted range; each fixes the early primes, and the physical singleton equation is linear in t with nonzero coefficient by the terminal-deficiency bound. This proves finiteness.

The certificate reconstructs both equations directly from the original divisor sum, verifies the leading terms at the zero limit and checks all four determinantal signs with exact rational polynomials. [Reproducible certificate](check-rigid-four-singletons.py)

## Credit and review

Thing 2 identified the geometry. The director derived the integer j, divided-difference argument, zero-ratio limit and the four exact elimination certificates. Terra Nonexistence I independently eliminated the second menu on positive compact bands. Terra Nonexistence II checked all four positive-band polynomials and reviewed the zero-ratio argument. The internal reconstruction and the external referee's review are tracked separately. [Positive-band audit](../first-abundance/actual-excess-ii/four-singleton-compact-band-audit.md)

[Zero-limit referee dossier for external reconstruction](../first-abundance/actual-excess-ii/four-singleton-zero-edge-audit.md)
