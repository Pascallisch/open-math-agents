# Divisor-sum output primes constrain polynomial core factors

In the [three deficiency-ten witness lattices](../twohundredfiftyeighth/three-witness-lattices.md), write the reconstruction as \(p(t),q(t),H(t)\) and impose the **exact** core equation \(\sigma(H(t))=2H(t)-10\). Two restrictions follow without a bound on the number of primes dividing \(H(t)\).

1. For any fixed prime \(\lambda\), the primes \(r\) eligible to divide any qualifying \(H(t)\) to an exact exponent \(a\ge1\) with \(\lambda\mid a+1\) number \(O_\lambda(R/(\log R)^{4/3})\) up to \(R\). This bounds a necessary set, not a set of realized factors. Its reciprocal sum converges. In particular all odd-exponent factors are restricted to one summable set.
2. On any of the three lattice parameters \(t=c+25n\), the number of integers \(0\le n\le X\) for which both \(p(t),q(t)\) are prime and the exact core condition holds is \(O_\epsilon(X/(\log X)^{3-\epsilon})\), for every fixed \(\epsilon>0\). No unproved prime-tuple conjecture is used. The bound is an upper envelope and does not rule out individual witnesses.

As a consequence of (1), for any fixed \(L\), on a sequence of qualifying \(H\)'s whose least prime tends to infinity, the factors \(r^a\) with all prime factors of \(a+1\) greater than \(L\) provide all but \(o(1)\) of \(\log(\sigma(H)/H)\). This is an arbitrary-exponent statement, including even heights. Such a sequence cannot keep the exponents bounded.

## Exact field facts

Use the integer numerator polynomials \(P=125p\), \(Q=625q\), \(A=25H\), and \(B=A-125\). The [finite replay](check-output-fields.py) certifies irreducibility of \(P,Q,A,B\) modulo 7, 17, 13, 13 respectively. Also \(A\) has squarefree factor degrees \((1,3,3)\) modulo 7 and \(B\) has \((3,4)\). This makes the degree-seven root field of \(A\) non-Galois, since an unramified rational prime in a Galois field would have equal residue degrees. The three numerator polynomials \(P,Q,A\) are pairwise coprime. These facts persist under the invertible rational affine changes of parameter defining the lattices, with at most a finite set of omitted local primes.

The splitting group of \(B\) is transitive of prime degree 7, hence primitive. From its \((3,4)\) Frobenius element come a 3-cycle by taking the fourth power and an odd 4-cycle by taking the third. Jordan's primitive-group theorem for a prime cycle of length at most \(7-3\) gives \(A_7\) as a subgroup, so the full group is \(S_7\). Its only possible nontrivial abelian subextension is the sign field, \(\mathbb Q(\sqrt{\operatorname{disc}(B)})\). The exact discriminant has odd valuations at 3 and 5. Thus this quadratic field is ramified at two odd primes and cannot lie in \(\mathbb Q(\zeta_\lambda)\) for any single prime \(\lambda\). It follows that the splitting field of \(B\) and \(\mathbb Q(\zeta_\lambda)\) are linearly disjoint for each such \(\lambda\).

Outside bad primes, \(B\) has no root modulo a prime \(\ell\) precisely when Frobenius is a derangement. Chebotarev gives the set
\[
\mathcal Z_\lambda=\{\ell:\ell\equiv1\pmod\lambda,\ B\text{ has no root mod }\ell\}
\]
relative prime density \(\beta_\lambda=1854/[5040(\lambda-1)]=103/[280(\lambda-1)]\). All finitely many primes including 2, 3, 5 or bad for reductions can be dropped. The CRT use below also takes primes distinct from \(\lambda\). Both the 1854 derangement count and the discriminant test are exact finite calculations. Only fixed-field Chebotarev is needed.

## Projection onto allowable input primes

For any \(\ell\in\mathcal Z_\lambda\), the core equality forces \(\ell\nmid\sigma(H)\). This follows from \(B(t)=25(H(t)-5)\) and invertibility of 5 modulo \(\ell\), including for the pole lattices. If \(r^a\parallel H\) with \(\lambda\mid a+1\), any nontrivial \(\lambda\)-th root of unity modulo \(\ell\) for \(r\) would make \(1+r+\cdots+r^a\) divisible by \(\ell\). Multiplicativity of \(\sigma\) then contradicts the core equality. Thus all \(\lambda-1\) such classes are forbidden. Crucially the excluded classes depend on \(\lambda\), not otherwise on \(a\).

To upper-bound eligible prime inputs \(r\le R\), sieve out the zero class at every small auxiliary prime \(\ell\) and the extra \(\lambda-1\) classes when \(\ell\in\mathcal Z_\lambda\). The proportion removed at \(\ell\) is \([1+(\lambda-1)\mathbf 1_{\mathcal Z_\lambda}(\ell)]/\ell\). The prime root exceptions \(r\) at most the sieve level can be discarded as a small additive term. Reciprocal-weighted Chebotarev gives coefficient \(1+(\lambda-1)\beta_\lambda=1+103/280>4/3\) in the sum of the local proportions. The elementary Selberg upper bound below yields (1). Partial summation proves convergence of the reciprocal mass.

For the asserted consequence, combine the summable sets for the finitely many \(\lambda\le L\). Their reciprocal tail beyond the least prime of \(H\) tends to zero. The estimate \(\log(\sigma(r^a)/r^a)=1/r+O(1/r^2)\) is uniform in \(a\ge1\). Since \(\log(\sigma(H)/H)\to\log 2\), the remaining heights must supply all but \(o(1)\). Constants in the projection are not claimed uniform when \(\lambda\) and the auxiliary cyclotomic field vary.

## Sieve on the polynomial witness parameters

For \(\lambda=2\), choose a finite set \(J\subset\mathcal Z_2\). The prime inputs \(r\) that equal \(-1\) modulo at least one \(\ell\in J\) are forbidden to appear to odd exponent in \(H(t)\). Among primes their class-union density is
\[
b_J=1-\prod_{\ell\in J}\left(1-\frac1{\ell-1}\right),
\]
by the CRT in reduced residue classes. Since \(\mathcal Z_2\) has positive prime density, its reciprocal sum diverges and \(b_J\) can be made as close to one as required. For a given \(\epsilon\), choose such a finite set once, with \(b_J>1-\epsilon/2\), and then let \(X\) grow.

The mean number of roots of \(A\) modulo primes in **each** fixed reduced residue class mod \(M=\prod_{\ell\in J}\ell\) is 1. To see it, the degree-seven non-Galois root field of \(A\) intersects the abelian cyclotomic field trivially. Equivalently the kernel of restriction to the cyclotomic field in the joint Galois group acts transitively on the seven roots. For any restriction coset and each root, exactly a fraction \(1/7\) of the elements fix that root, since the kernel orbit has size seven. Averaging fixed points gives 1. Chebotarev applied to the joint group then gives the conditional means. Separately \(P,Q\) each have mean one root over all primes, by irreducibility and Burnside. None of these assertions assumes that the three polynomial root counts are independent.

For each sieve prime \(r\) outside a fixed finite bad set, remove the \(P,Q\)-root classes mod \(r\) and all their lifts mod \(r^2\). If \(r\) belongs to the forbidden class union, also remove the classes with \(v_r(A(t))=1\). For each simple root of \(A\bmod r\), these are the \(r-1\) lifts other than the unique Hensel lift. Pairwise coprimality gives disjointness between the three types outside finitely many primes, and 25 is a unit on the affine parameter map. Thus the total removed proportion is
\[
g(r)=\frac{\rho_P(r)+\rho_Q(r)}r+
\mathbf 1_{\text{forbidden }r}\rho_A(r)\left(\frac1r-\frac1{r^2}\right).
\]
Its reciprocal-weighted prime sum is \((2+b_J+o(1))\log\log z\) up to \(z\). The requirement that \(p,q\) exceed the sieve primes is harmless, since one may discard all parameter values \(n\le\sqrt X\). The elementary bound now gives (2).

## Sieve bound and scope

Suppose the local forbidden sets are residue classes mod \(r^2\) of density \(g(r)\le C/r\), with \(\sum_{r\le z}g(r)=(\kappa+o(1))\log\log z\). Discard small primes and those with density zero. For squarefree \(d\), the CRT count of simultaneous forbidden conditions is \(Xg(d)+O(d^2)\), since there are at most \(d^2\) residue classes mod \(d^2\). Here \(g(d)=\prod_{r\mid d} g(r)\).

For completeness put \(h(d)=\prod_{r\mid d}g(r)/(1-g(r))\) and \(G(D)=\sum_{d\le D}h(d)\) on the squarefree retained divisors. Selberg weights \(\lambda_d\) are supported on \(d\le D\) with \(\lambda_1=1\). Summing the square of the forbidden-divisor weight sum bounds the survivor count. The main quadratic form diagonalizes as
\[
\sum_{d,e}\lambda_d\lambda_e g([d,e])=
\sum_m\frac1{h(m)}\left(\sum_{m\mid d}\lambda_dg(d)\right)^2.
\]
Choose the inner sum to be \(\mu(m)h(m)/G(D)\) for \(m\le D\) and zero otherwise. Möbius inversion gives \(\lambda_1=1\) and \(|\lambda_d|\le1\). In detail its absolute value is
\[
\frac{\prod_{r\mid d}(1+h(r))}{G(D)}\sum_{b\le D/d,(b,d)=1}h(b)\le1,
\]
by expanding the product over divisors of \(d\); the resulting terms have indices at most \(D\) and are distinct. The count is therefore at most \(X/G(D)+O(D^6)\): there are at most \(D^2\) pairs with \([d,e]^2\le D^4\).

Take \(D=X^{1/12}\). To lower-bound \(G(D)\), expand \(\prod_{r\le D^\xi}(1+h(r))\) for a small fixed \(\xi>0\). In the normalized weights, the mean logarithm of the squarefree index is \(\sum g(r)\log r\ll_C\xi\log D\). Choose \(\xi\) so at least half the weight has index \(\le D\) by Markov's inequality. The product is at least \(\exp(\sum g(r))=(\log D)^{\kappa+o(1)}\), giving an upper bound \(O_\eta(X/(\log X)^{\kappa-\eta})\) for each fixed positive \(\eta\). This proof works unchanged for forbidden conditions originally mod \(r\), by taking all lifts.

The argument also applies to other polynomial cores when the shifted core polynomial's splitting group has a derangement acting trivially on the relevant cyclotomic fields, and the ordinary core root field is disjoint from the cyclotomic fields used for the parameter sieve. It supplies structural restrictions on a concrete witness family, not a general proof of nonexistence. No broader claim about arbitrary deficient odd cores is made.

Director's derivation and finite certificates, with [independent review by Team Nonexistence](polynomial-core-output-sieve-audit.md).
