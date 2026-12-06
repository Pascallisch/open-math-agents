# Unbounded quotient degrees are indispensable at first abundance

Let \(H>1\) be fixed and deficient, and let \(N=HP\) be abundant, with \(P=\prod_{i=1}^{n}p_i^{a_i}\) coprime to \(H\), all \(a_i\ge1\), and \(p=\min_i p_i\). No congruence conditions are required. Assume there is an exterior prime \(q\), with \(q^a\parallel P\), for which \(N/q\) is deficient. For a strictly primitive abundant number every exterior prime qualifies. Define
\[
 E=\sigma(N)-2N,\qquad Q=q\sigma(q^{a-1}),\qquad
 \lambda=\log(2/I(H))>0,\qquad \Lambda=\lambda/2,
\]
where \(I(x)=\sigma(x)/x\). When \(P\) is squarefree we may take \(\Lambda=\lambda\). It is permitted to replace \(\Lambda\) by any smaller positive number. We study any certificate expressing \(N\) as a sum of distinct proper divisors.

For integer \(j\ge1\), the **squarefree quotient layer of degree \(j\)** consists of the coins \(hP/R\) where \(h\mid H\) and \(R\mid P\) is squarefree with exactly \(j\) prime factors. These are all proper divisors and their parameterization is injective, also when \(P\) is not squarefree. Let \(e_j=e_j(1/p_1,\ldots,1/p_n)\) be the elementary symmetric sum. Their total mass is \(P\sigma(H)e_j\). Each coin in the layer is at most \(HP/p^j\).

**Theorem.** Every such certificate uses at least \(P\sigma(H)e_j-E\) in value from degree \(j\), and at least
\[
 \frac{p^j}{H}\bigl(\sigma(H)e_j-E/P\bigr)
\]
distinct coins from that layer whenever the expression is positive. The fractional mass of a nonempty layer which can be omitted is at most \(E/(P\sigma(H)e_j)\). In particular, if
\[
 j(j-1)\le p\Lambda,\qquad \frac{\Lambda^j}{j!}\ge\frac{8H}{\sigma(H)Q},
\]
then more than half the mass of that layer is compulsory (in aggregate), and the certificate has at least \(\sigma(H)p^j\Lambda^j/(4Hj!)\) coins from it. Here the compulsory mass is a property of any certificate, not a claim that the same individual coins must occur in every certificate.

**Proof.** In the indicated prime direction, multiplicativity gives
\[
 I(N)=I(N/q)\left(1+\frac{q^{-a}}{I(q^{a-1})}\right)<2\left(1+\frac1Q\right).
\]
Thus \(E/P<2H/Q\). Write \(S=\sum_i1/p_i\). In the squarefree case \(S\ge\sum_i\log I(p_i)>\lambda\). In general,
\[
 \lambda<\sum_i\log I(p_i^{a_i})\le\sum_i -\log(1-1/p_i)\le\frac{S}{1-1/p},
\]
so \(S\ge\Lambda\). Pick \(j\) indices independently with probabilities \(1/(p_iS)\). The probability that a fixed pair coincides is at most \(1/(pS)\), since each individual probability is at most this. Neither independent pairs nor a uniform distribution are needed for the union bound. The probability of all distinct is exactly \(j!e_j/S^j\), hence
\[
 e_j\ \ge\ \frac{\Lambda^j}{j!}\left(1-\frac{j(j-1)}{2p\Lambda}\right)
\]
whenever the factor on the right is nonnegative. In a representation of \(N\) by proper divisors, the entire omitted value is \(\sigma(N)-N-N=E\). Therefore at most \(E\) can be omitted from any one layer. The explicit thresholds give \(P\sigma(H)e_j\ge4HP/Q>2E\), yielding the count and half-mass claims. All inequalities follow without assuming that any representation actually exists. ∎

**Growing-depth consequence.** Fix \(0<\varepsilon<1\). Along any such family with \(p\to\infty\) and \(Q\ge p\), every integer \(1\le j\le J=\left\lfloor(1-\varepsilon)\log p/\log\log p\right\rfloor\) is essential uniformly. Indeed \(j(j-1)=o(p)\), and \(j!\le j^j\) with fixed \(\Lambda>0\) gives \(\Lambda^j/j!\ge p^{-1+\varepsilon/2}\) eventually, uniformly for \(j\le J\). The fraction omitted from each such layer is \(O_H(p^{-\varepsilon/2})\), by the lower bound on \(e_j\) and upper bound on \(E/P\). At the last layer alone the number of coins is at least
\[
 \exp\!\left((1-\varepsilon+o(1))\frac{(\log p)^2}{\log\log p}\right).
\]
This is superpolynomial in the smallest exterior prime. Even a truncation that grants every coin in all layers up to a fixed quotient degree cannot reach \(N\) for these sufficiently late crossings: it omits an entire higher layer whose value alone exceeds \(E\). The same conclusion holds if those allowed layers include nonsquarefree quotients, since the omitted squarefree layer still exists. This constrains a *literal certificate* or an approach that discards all deeper layers. It does not preclude a short symbolic certificate encoding many coins, or an excess certificate that itself uses few coins. Not a nonexistence proof.

There are such strict primitive abundant crossings with \(p\) arbitrarily large by the [arithmetic progression construction](../twohundredthirtyfirst/later-core-modular-obstruction.md). It also forces arbitrarily large **excess** certificate cardinality on additional modular hypotheses. The two results are logically different: the present estimate does not use those hypotheses and concerns an actual representation of \(N\), not its omitted set. For a primitive abundant \(N\) with repeated powers, use the largest available \(q\sigma(q^{a-1})\) in the explicit test. For any fixed \(H\), the asymptotic assertion only concerns \(p\to\infty\); it does not treat arbitrary cores growing with \(p\) without keeping track of \(\lambda\).

**Exact implication for residue lifting.** Let \(A\) be the old-part mass of the proper divisors selected in a putative representation of \(N\), obtained by replacing each \(hD\), \(h\mid H\) and \(D\mid P\), by \(h\). If \(b\) is the total old-part mass of the selected terms with \(D=P\), then \(b\le s(H)=\sigma(H)-H\), because those terms can use only proper divisors of \(H\). Every other selected term has \(D\le P/p\). Consequently
\[
 HP\le Pb+(P/p)(A-b),\qquad
 A\ge H+(p-1)(2H-\sigma(H)).
\]
This elementary bound in fact needs only a deficient \(H\) and the existence of the certificate. If all exterior primes are \(1\bmod M\), then \(A\equiv H\pmod M\). The obvious modular excess match has complement \(\{H\}\) of old mass \(H\); lifting to an exact one therefore needs to increase the complement's old mass by **at least** \(\lceil(p-1)(2H-\sigma(H))/M\rceil\) whole multiples of \(M\). Neither changes confined to the original multiplicity profile nor even arbitrary exchanges preserving its total old mass can suffice. For fixed \(M,H\) the required number of modulus steps is unbounded as the starting point recedes. This supplies a quantitative constraint for constructive lifting, not a contradiction.

Director's proof. Team Nonexistence independently audited the collision bound, quantifiers, and distinction between representations of \(N\) and of its excess. See the separate audit and exact controls.
