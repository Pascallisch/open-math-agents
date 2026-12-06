# How many divisor rows must a complementary seed use?

Let \(N=HU\) be odd strictly primitive abundant, with \((H,U)=1\), \(H>1\) and \(U>1\). Strict primitivity means every proper divisor is deficient. Put \(S=\sigma(H)\), \(\delta=2H-S>0\), and \(E=\sigma(N)-2N>0\). The First-Abundance specialist's [exact row transfer](distributed-block-overlap.md) uses rows
\[
\{(U/v)e:e\mid H\},\qquad v\mid U,\ v>1.
\]
They are disjoint proper divisors with total \(\delta U+E\). A chosen sum \(\delta U\) from these rows therefore immediately complements to the **actual** excess \(E\). Conversely this is equivalent to an excess representation in those rows, which includes every possible excess representation when \(E<U\) since omitted top-layer coins are all at least \(U\).

The transfer does not by itself give a simpler positive seed. Below are two precise obstructions to such a simplification in the many-small-block regime.

## Missing cross-component rows have an exact cost

For each used row, write \(t_v\) for its nonzero sum of unscaled \(H\)-divisors. The seed equation is \(\sum_v t_v/v=\delta\). By the specialist's strict-primitivity argument, for each \(r^a\parallel U\) at least one used \(v\) contains the entire block \(r^a\). Form the hypergraph on the distinct tail primes, with one edge for the prime support of each used \(v\). Let the \(c\) connected components have products \(U_i\) of their whole prime-power blocks, and let
\[
\alpha_i=\sum_{v\mid U_i}t_v/v,\qquad x_i=\sigma(U_i)/U_i-1 .
\]
The groups are disjoint and nonempty. Since the denominator of \(\alpha_i\) divides \(U_i\), these denominators are pairwise coprime. The integer equation \(\sum_i\alpha_i=\delta\) forces each \(\alpha_i\) to be an integer (multiply by \(U\) and reduce modulo \(U_i\)). Thus \(\alpha_i\ge1\), \(c\le\delta\) and \(\alpha_i\le S x_i\) by the capacity of all rows supported in component \(i\).

Every mixed-component row is entirely omitted, with sum included in the omitted mass \(E\). This proves
\[
E\ge S U\left[\prod_i(1+x_i)-1-\sum_i x_i\right]
\ge\frac{U}{S}\sum_{i<j}\alpha_i\alpha_j
\ge\frac{U}{S}(c-1)(\delta-c/2).
\]
The last inequality follows by minimizing the cross sum among positive integers totaling \(\delta\): moving one from the smaller of two entries greater than one to the larger increases their squared sum, so minimum cross sum occurs at \((\delta-c+1,1,\ldots,1)\).

If \(\delta=1\), the support graph must be connected. The same holds for \(\delta\ge2\) and \(E<(\delta-1)U/S\), since for \(2\le c\le\delta\) the lower bound is at least \((\delta-1)U/S\). If each allowed row touches at most \(k\ge2\) distinct primes, connectivity requires at least \(\lceil(\omega(U)-1)/(k-1)\rceil\) chosen rows: one hyperedge can reduce the number of components by at most \(k-1\). This improves the coverage bound when the omitted-mass condition applies. It neither requires nor ensures that a connected choice actually represents \(\delta U\).

## Higher rows cannot all be omitted at low excess

Let \(P\) be the largest tail prime, and let \(w_i=\sigma(r_i^{a_i})/r_i^{a_i}-1\ge1/P\) over the distinct tail bases. If every chosen denominator has prime support of size at most \(k\), its complement loses every larger-support row. Thus
\[
E\ge S U\sum_{j>k} e_j(w_1,\ldots,w_{\omega(U)})
\ge S U\binom{\omega(U)}{k+1} P^{-k-1}.
\]
Here \(e_j\) is the elementary symmetric sum; the exact loss comes from grouping configurations by the subset of prime bases in their denominator. In particular if \(E\le U^{1-\eta}\) for fixed \(\eta>0\), and the largest tail block is \(U^{o(1)}\), no fixed support-depth cutoff can give a seed for all sufficiently large \(U\). This is a barrier to templates, not to odd-weird nonexistence.

There is also a bound on the number of rows forced **in their entirety**. All their coin weights are at least \(U/v\), so a row with \(U/v>E\) cannot omit any coin at all. Suppose \(E\le U^{1/2-\varepsilon}\), and let \(X\) be the largest complete prime power of \(U\). For a uniformly random divisor \(v\mid U\), its exponent choices are independent and uniform, so \(\log v\) has mean \((\log U)/2\) and summand ranges \(\log(r_i^{a_i})\). The sum of squared ranges is at most \(\log X\log U\). Hoeffding's inequality gives
\[
\Pr(\log v>(1/2+\varepsilon/2)\log U)\le
\exp\big(-\tfrac12\varepsilon^2 \log U/\log X\big).
\]
For all other \(v>1\), \(U/v>E\) holds. Hence the fraction of lower rows not already forced entirely is at most this bound times \(\tau(U)/(\tau(U)-1)\), which tends to zero for \(X=U^{o(1)}\). This is about uniform **divisor** sampling only, not a claim of independence of subset-sum events. It explains why a positive complementary seed in this regime must account for nearly all rows, even though the omitted mass may have a very short description.

The rank-unrestricted opportunity is to account for all forced rows implicitly and understand the surviving low-weight interface. Neither transfer nor the row lower bounds gives a universal interval or proves that the interface hits the actual excess.

First-Abundance specialist's transfer, sharp cover condition and actual control; director's component, depth and full-row saturation results. [Independent audit](row-hypergraph-audit.md). No external priority claim.

[Director literal controls](check-rows.py) and [receipt](check-rows.out).
