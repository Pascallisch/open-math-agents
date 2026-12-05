# Exact follow-on tests for the two remaining targets

## Two fresh prime powers over a deficient cofactor

Fix a deficient cofactor \(T\) for the exact C231 equation and set \(A=77T\), \(B=64\sigma(T)\), \(D=A-B>0\). If two fresh primes \(p<q\) complete it by their positive powers, saturation requires
\[
       Dp^2-2Bp-A<0 .
\]
Indeed \(q\ge p+2\), and the product \(p/(p-1)\cdot q/(q-1)\) is at most \(p(p+2)/((p-1)(p+1))\). This bounds the smaller base. Team Existence also obtained a finite bound on the larger base for each fixed smaller base and an exact factorization that treats both exponents without iterating through their pairs. See the companion proof.

For the prescribed first square \(p^2\), write \(F=B(p^2+p+1)\) and \(G=Ap^2-F\). For an exact completion \(G>0\), since otherwise the prefix residual is nonnegative and attaching any prime power yields a residual above 1. If the other exponent is 1, the only candidate is \(q=(F-1)/G\). If it is at least two, the intermediate prime-exponent-one prefix must also be deficient. Its residual \(F-qG\) is strictly negative, so \(qG>F\). Saturation for eventual abundance gives \(qG<F+G\). Thus there is only one candidate \(q=\lfloor F/G\rfloor+1\). Its exponent is decided by the exact power equation
\[
             (F+G-qG)q^b=F+q-1 .
\]

For the 61 deficient deletion cores of the baseline control, the exact prime bounds and inverse tests give 29,336 allowed first-prime cases, 14,216 deficient first squares, and no integer completion with a larger prime of **any** exponent. Team Existence independently checked the two-square subcase using a discriminant test. The all-exponents factorization supplies an exact finite method for the remaining first exponents, but its complete computational replay has not been performed. [Director's inverse replay](check-two-blocks.py) · [Team Existence's square check](two_square_block_exact.py) · [General finite method](two-fresh-block-inversion.md)

## Congruences in the actual distant gap at \(X=40005\)

If \(N=40005\,U\) has its actual excess in \(79872<E<q=P^-(U)\), then \(\gcd(U,79872)=1\). From the defining equality,
\[
 \gcd(E,79872)=\gcd(80010,79872)=6,\qquad
 E=6m,\qquad 13312\sigma(U)-13335U=m .
\]
Thus \(m>13312\), \(m\) is odd, \(13\nmid m\), and \(m\equiv3U\pmod{13}\). Also \(\gcd(U,\sigma(U))=1\): any common prime would divide \(E\) and is at least \(q>E\). These restrictions apply without a rank or exponent bound.

The first admissible positive excess above 79872 is 79878, hence \(q\ge79889\). Even taking the 138 smallest candidate *odd integers* from 79889 rather than distinct primes, the saturated abundancy product is below 2 by exact rational comparison. Therefore a candidate in this gap needs at least **139** distinct additional primes. An exact abundant number in the interval would be a witness, and these restrictions leave that arithmetic question open.

Team Nonexistence derived these congruences and the exact 139-prime bound. The director independently checked the product and the relation to the gap. [Integer replay](check-40005-high-gap.py)
