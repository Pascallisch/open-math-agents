# A joint output sieve for several prime bases and for a varying excess

For an actual odd integer with exact excess \(E>0\), mark \(k\) complete prime-power blocks \(q_i^{a_i}\) and write
\[
 N=K W^2\prod_{i=1}^k q_i^{a_i},
\]
where \(K\) is the squarefree kernel **of the remaining cofactor** and the marked bases are distinct and coprime to it. Prescribe fixed integers \(L_i>1\) with \(L_i\mid a_i+1\); the actual heights may vary. Define
\[
 \lambda=\tfrac12\sum_{i=1}^k(\tau(L_i)-1),\qquad \kappa=k+\lambda.
\]
The following bounds are for prime-base tuples that can occur in such factorizations, not an assertion that every compatible tuple gives a solution.

1. **Fixed \(E\), at least two marked odd-height blocks.** In rectangular intervals for the marked primes with volume \(V\) and minimum side \(Y\ge3\), for each fixed \(K\) the number of possible tuples is
   \[
     O_{k,\mathbf L}\left(
       \frac{V\, [1+\log\log(3E+10)]^\lambda}{(\log Y)^\kappa}
       \right).
   \]
   The constant does not depend on \(K\), the actual heights or the square part of the remaining cofactor. It is **not** a count for a union over varying complementary kernels. If all odd-height blocks are among the marks, that complementary kernel is \(K=1\), even though the remaining square part is completely unspecified.
2. **Varying \(E\), any marked heights, including one block.** Add one interval for \(E\) to the box, include its side in \(V\) and \(Y\), and keep \(K\) fixed as above. The number of compatible prime-tuple/excess pairs is
   \[
                  O_{k,\mathbf L}\big(V/(\log Y)^\kappa\big).
   \]
   No bound on the magnitude of \(E\) is needed apart from its belonging to the stated interval. The interval length matters; this does not remove the loss for a singleton excess in the fixed-\(E\) assertion.

For example, two odd-height blocks with successors divisible by 4, and every other height even, give a joint count with denominator \((\log Y)^4\) for each fixed excess, apart from its stated log-log factor. If only order two is imposed on \(k\ge2\) odd-height blocks, the exponent is \(3k/2\). This improves the joint analysis, which cannot be obtained by multiplying the per-kernel bounds of [R295](../twohundredninetyfifth/twisted-output-sieve.md).

## The simultaneous local restriction

At an odd sieve prime \(\ell\), first exclude a zero marked coordinate. Write \(R_i(\ell)\) for the nonzero residues of exact order \(d>1\) with \(d\mid L_i\), and \(r_i(\ell)=|R_i(\ell)|\). If any marked coordinate is in its \(R_i(\ell)\), its actual Euler factor is divisible by \(\ell\), and hence so is \(\sigma(N)\). If \(E\not\equiv0\bmod\ell\), the exact equation gives \(2N\equiv -E\bmod\ell\); for \(\ell\nmid K\) this forces
\[
          \chi_\ell\!\left(K\prod_{j:\ a_j\ {\rm odd}}q_j\right)
                             =\chi_\ell(-2E).                         \tag{1}
\]
The square part of the cofactor is automatically a unit at such a solution. The required sign is the **same** for every triggering coordinate, so the events are not treated as independent. For \(\ell\mid K\) the triggering events are genuinely impossible when \(E\) is a unit. We may relax that condition to (1) with \(K\) replaced by 1 at those primes. This convenient relaxation gives constants independent of the value of the fixed \(K\).

For fixed unit \(E\) and a given coordinate held at a triggering residue, at least one **different** marked odd-height coordinate supplies a free quadratic character. Exactly half the remaining all-unit tuples violate (1). Events at two different triggering coordinates intersect in at most \(r_i r_j(\ell-1)^{k-2}\) tuples, without any independence assumption. Therefore the proportion \(g(\ell)\) forbidden is
\[
 g(\ell)=\frac{k}{\ell}
    +\frac{\sum_i r_i(\ell)}{2\ell}\mathbf 1_{\ell\nmid 2E}
    +O_{k,\mathbf L}(\ell^{-2}).
\]
For variable \(E\), count all its residues and forbid the sign mismatch only for unit \(E\). Independently of the parity pattern of the heights, exactly half the unit \(E\) residues violate (1) at each triggering tuple. The proportion is now \(k/\ell+(\sum_i r_i(\ell))/(2\ell)+O(\ell^{-2})\); the missing residue \(E=0\) costs only \(O(\ell^{-2})\) in this box.

There is also an exact finite formula useful for implementing the sieve. On the all-unit prime-coordinate tuples, the number triggering at least one order event is
\[
       B=(\ell-1)^k-\prod_i(\ell-1-r_i).
\]
For variable \(E\) the exact number of sign failures is \((\ell-1)B/2\). For fixed unit \(E\), let \(\eta_i=\sum_{q\in R_i}\chi_\ell(q)\) at the odd-height indices. The character sum on the triggering all-unit tuples is the negative of
\(\prod_{i\ {\rm odd}}(-\eta_i)\prod_{i\ {\rm even}}(\ell-1-r_i)\).
Subtract the sign required in (1) times this sum from \(B\) and divide by two to get the exact sign-failure count. This is the union of triggering lines, not a product of separate one-base sieve probabilities.

## Upper bound in boxes

The order count is \(r_i(\ell)=\sum_{d>1,\ d\mid L_i}\varphi(d)\,\mathbf1_{\ell\equiv1\bmod d}\). Mertens in these fixed progressions gives \(\kappa\log\log z+O(1)\) for the local density sum in the variable-\(E\) case. For fixed \(E\) the lost sum over divisors of \(2E\) is at most \(\lambda\log(1+\log\log(3E+10))+O(1)\): split at \(\log(3E+10)\), use the same progression estimates for the smaller primes, and bound the sum of reciprocals of larger prime divisors by an absolute constant.

For completeness, the rectangular sieve just uses the [earlier Selberg weights](../twohundredninetyfourth/cyclotomic-output-sieve.md). Let \(n\) be the number of box coordinates, including \(E\) only in the second assertion. If \(\rho(d)\) counts forbidden residue vectors at every prime dividing squarefree \(d\), CRT and interval counting give
\[
  \#A_d=V\rho(d)/d^n+
      O_n\big((V/Y)\rho(d)/d^{n-1}\big),\qquad d\le Y.
\]
Ignore a fixed initial prime range so \(\rho(\ell)\le\ell^{n-1/2}\). With weights supported to \(D=\lfloor Y^{1/5}\rfloor\), each lcm is at most \(D^2\), and the total error is \(O((V/Y)D^3)\). The coefficients can be chosen with absolute value at most one using the earlier quadratic minimization. Its main factor is \(1/G_D\), with \(G_D=\sum_{d\le D}\mu^2(d)\prod_{\ell\mid d}g(\ell)/(1-g(\ell))\). Truncate its Euler product at \(D^\epsilon\) for fixed small \(\epsilon\). The expectation of log divisor under the corresponding product weight is \(O(\epsilon\log D)\), uniformly in \(E,K\), so positive weight lies at divisors at most \(D\). Mertens and the above loss bound now give the displayed estimates. Tuples with a marked prime itself a sieve prime contribute \(O(kVD/Y)\) and are restored separately.

Director derivation, with the joint count, uniformity scope, mixed heights, variable-excess extension and loss factor independently checked by Team Nonexistence. The theorem is a necessary joint screening bound and does not assert a bound uniform in increasing \(k,\mathbf L\), a global count when kernels also vary freely, or a witness.

[Independent audit](independent-audit.md) · [Literal tuple replay](check-joint-cyclotomic.py) · [Replay output](check-joint-cyclotomic.out). The replay checks 848 fixed-excess tuple density counts, 80 variable-excess averages, and 268 exact abundant-factor instances of the common sign identity.
