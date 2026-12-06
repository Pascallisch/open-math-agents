# Three necessary parameter lattices and a direct witness test

Consider the first surviving polynomial boundary of the [reversed mixed completion](../twohundredfiftysixth/reciprocal-zero-boundary.md) with core deficiency 10 and final excess 6. It occurs at \(x_4=0\), after the exclusion of \(x_3=0\), and \(t=x_3>0\) for sufficiently large candidates on this boundary. The paper record distinguishes this one possible family from all other mixed or larger rank completions.

The R256 recurrence gives \(t\in\mathbb Z[1/5]\). Starting from \(x_3=t,x_4=0\), backwards reconstruction gives rational polynomials \(p,q,H\) of degrees \(7,9,7\). There are **exactly three lattices** on which all three values are integers:
\[
t\in (10+25\mathbb Z)\ \cup\ (7/5+25\mathbb Z)\ \cup\ (107/5+25\mathbb Z).
\]
In all three, \(H\equiv3\pmod5\). In particular the denominator-five possibilities are genuine and cannot be discarded by assuming \(t\) integral.

**Witness criterion.** On any of these lattices take \(t>0\), \(t\equiv0\pmod3\) and \(t\equiv0,2,4\pmod8\). Rational residue here is reduction using the inverse of 5. If \(p,q\) are prime and \(\sigma(H)=2H-10\), then \(Hp^2q\) is odd weird. No subset-sum test remains. A sufficiently large candidate on this boundary necessarily meets all the stated lattice and residue restrictions. This criterion does not say that any such core passes the divisor-sum equality.

## Reconstruction and exact test

Use \(e=3/5\) and the alternating quartics of R256. Reconstruct \(x_{i-1}=(F_i(x_i)-1-x_ix_{i+1})/[x_i(1+x_ix_{i+1})]\) as a polynomial for \(i=3,2,1\). Put \(P=x_0\), \(y=x_1\), \(z=x_2\), \(p=P-1\),
\[
H=5(p-y),\qquad q=P[y^2+(3+e)y+4-Pz]-p-y-(3+e).
\]
The first two polynomials of the earlier state are \(z=t^3+(18/5)t^2+4t+3\) and \(25y=25t^5+180t^4+524t^3+795t^2+645t+210\). The [symbolic replay](check-witness-lattices.py) derives and checks the further polynomials. In particular \(p,q,H>0\) and \(q>p\) for positive \(t\), and the following is an exact polynomial identity.
\[
(2H-10)(p^2+p+1)(q+1)-2Hp^2q=6.
\]
The only residues where both \(p,q\) are 3-units are \(t\equiv0\pmod3\), where \((p,q,H)\equiv(2,1,1)\pmod3\). These positive permitted parameter values have \(t\ge132/5\) by the lattices and parity, so \(p,q>26267\). If \(p,q\) are prime, both are fresh. Indeed the absolute resultants of the integer numerator polynomials of \((p,H)\) and \((q,H)\) are \(3^2 5^{41}\) and \(2^3 5^{51} 26267\) respectively. Reduction of the numerators modulo either base is valid because they exceed 5. Oddness of \(p,q,H\) follows from the even residue of \(t\).

Consequently the polynomial identity is the exact divisor-sum excess identity when the core equality holds. An odd number with excess six and no divisor 5 is weird. Indeed the only possible distinct odd summands up to six are 1, 3 and 5, and the only subset totaling six is \(\{1,5\}\). Positivity of the excess ensures abundance. Also \(Hp^2\) is deficient in this construction, since \(\sigma(Hp^2)=q(2Hp^2-\sigma(Hp^2))+6\) and \(\sigma(Hp^2)>6\). The stronger statement that *every* proper divisor is deficient is not needed or asserted.

## Why the list of lattices is complete

For the monic degree-seven \(p\), the coefficient of degree \(j\) has 5-adic valuation at least \(-(7-j)\). Thus at \(v_5(t)<-1\) the leading monomial has uniquely minimal and strictly negative valuation, precluding integral \(p\). If \(t\) is integral, \(125p\equiv2t^4\pmod5\) implies \(5\mid t\). Putting \(t=5v\) leaves \(5p\equiv v+3\pmod5\), so \(t\equiv10\pmod{25}\). On the latter lattice all three expansions have integer coefficients.

For \(v_5(t)=-1\) put \(t=u/5\), \(5\nmid u\), and \(f(u)=5^7p(u/5)\). Integrality of \(p\) needs \(5^7\mid f(u)\), whose reduction modulo five initially forces \(u\equiv2\pmod5\). With \(u=2+5w\), the polynomial \(f(2+5w)/125\) is integral and reduces modulo five to \(w^3+2w^2+3w+4\), with only root 1. Thus \(u\equiv7\pmod{25}\), allowing \(t=7/5+5v\). Here the reductions of \(5p,5q\) modulo five are respectively
\[
v(v+1)(v+3),\qquad v(v+1)(2v^2+v+2).
\]
All coefficients of both scaled polynomials are integral. The simultaneous roots modulo five are precisely 0 and 4. These give the two denominator-five lattices. Direct expansion in those two lattices gives integer coefficients of \(p,q,H\) and \(H\equiv3\pmod5\). The same congruence was checked on the integer lattice, and the exclusion of \(t\equiv6\pmod8\) for an actual core is the [R257 core obstruction](../twohundredfiftyseventh/modular-zero-index.md).

## Certified prime-pair controls are not witnesses

Each lattice has an exact pair of distinct fresh prime outputs, at \(t=103860\), \(84882/5\), and \(334482/5\), respectively. The [recursive Pocklington certificates](prime-controls.json) and [integer verifier](check-prime-controls.py) certify all six primes and the algebraic identity. All three cores fail the required divisor-sum equality. The first and third have an exact prime power whose divisor sum fails to divide \(2H-10\). The middle core has no prime below 1001, and its rational abundancy upper bound is already too small. These are controls showing that joint primality can occur on each lattice, with no odd weird candidate produced.

Director's construction, valuation split and prime certificates. Team Existence independently reproduced the [polynomial witness converse, freshness and exact rejection of three integer-lane controls](reverse-mixed-boundary-construction-audit.md). Team Nonexistence independently reconstructed the polynomials and [audited all three integrality lattices](reverse-mixed-boundary-pole-audit.md).
