# Coprime square factors on the dominant excess-four branch

4 December 2026. Suppose an odd weird integer \(N=p^a x^2\) with excess four lies on the previously established multiplier-one branch, where \(p\) is an odd prime and \(a\ge3\) is odd. For a dominating block \(p^a\ge x^2\), this reduction is automatic because \(2p^{a-2}\ge4\). Write \(t=(a+1)/2\). The following statements apply simultaneously to all cofactor ranks:
\[
 p\equiv1\pmod {48},\qquad a\equiv5\pmod {48},\qquad a\ge53.
\]
The number of possible primes \(p\le X\) over all such exponents is \(O(X/(\log X)^{13/4})\). The proof adds exact restrictions to the known norm sieve for this branch. [Existing multiplier argument](../nonexistence/dominant-class-number.md) · [Existing exponent-uniform norm sieve](../existence/dominant-direct.md)

## Two odd squares

The multiplier-one equation is \(2x^2=S_{2t-1}(p)-4p\), where \(S_j(p)=1+p+\dots+p^j\). Multiplying by \(p-1\) changes its right side to \(p^{2t}-(2p-1)^2\). Factor and cancel \(p-1\) to obtain
\[
 x^2=A B,\qquad A=S_{t-1}(p)-2,\qquad B=(p^t+2p-1)/2 .
\]
The two positive integers are odd, since their product is odd. Any common odd prime would divide \((p-1)A=p^t-(2p-1)\) and \(2B=p^t+(2p-1)\), hence both \(p\) and \(2p-1\), impossible. Thus both individually are odd squares.

Because \(x\) is odd, reducing the original equation modulo 4 forces \(p\equiv1\pmod4\) and \(t\) odd. The curve at \(p\) itself imposes \((2/p)=1\) as \(2x^2\equiv1\pmod p\). Consequently \(p\equiv1\pmod8\). Write \(p=1+8s\) modulo 16. Then \(p^t\equiv1+8s\pmod {16}\), so \(B\equiv1+4s\pmod8\). Being an odd square forces \(s\) even. Also \(A\equiv t-2\pmod8\), so \(t\equiv3\pmod8\).

Weirdness gives \(3\nmid px\), since \(4=1+3\) is an available excess representation otherwise. For \(p\equiv-1\pmod3\) one has \(A\equiv-1\pmod3\), impossible. Thus \(p\equiv1\pmod3\), and \(A\not\equiv0\pmod3\) because \(3\nmid x\). Hence \(t-2\equiv1\pmod3\). Combining the congruences gives \(p\equiv1\pmod {48},\ t\equiv3\pmod {24}\). At \(t=3\), \(A=p^2+p-1\) is strictly between \(p^2\) and \((p+1)^2\). The first viable exponent is therefore at least 53.

## Four simultaneous prime-factor restrictions

In the following table ignore the finitely many primes dividing 6 or colliding between the indicated polynomials. For every odd prime \(r\) dividing one of these evaluations, its residue restrictions follow from the coprime squares and the norm identity.

| Polynomial vanishing at \(p\bmod r\) | Necessary square residues | Sieve dimension beyond primality |
|---|---|---:|
| \(p+1\) | \(A=-1,B=-2\) modulo \(r\), so \(r\equiv1\pmod8\) | \(3/4\) |
| \(p^2+p+1\) | \(p^t=1\) and \(A=-2\) modulo \(r\) | \(1/2\) |
| \(p^2-p+1\) | \(p^t=-1,\ p-1=p^2\) and \(A=2p^2\) modulo \(r\) | \(1/2\) |
| \(2p-1\) | The known identity \(p^{2t}-2(p-1)x^2=(2p-1)^2\) gives \((-1/r)=1\) | \(1/2\) |

For the third row, \(p\) has order six and \(t\equiv3\pmod6\), so \(A=(p^t-1)/(p-1)-2=-2p/(p-1)=2p^2\). Each cyclotomic quadratic has two roots when \(r\equiv1\pmod3\). Among these primes the respective independent quadratic character at discriminant −8 or 8 is −1 with relative density one half, by primes in residue classes modulo 24. Hence each row excludes two classes for a prime progression union of density \(1/4\), giving dimension \(1/2\). The linear rows each exclude one class on progression unions of density \(3/4\) and \(1/2\), respectively. Distinct irreducible polynomials here share no complex root, so finitely many primes dividing resultants suffice to separate the excluded residue classes. They are also distinct from zero beyond finitely many primes. The total dimension with primality is \(1+3/4+3/2=13/4\). An upper-bound sieve on integers through \(X\) gives the stated estimate just as for the existing norm sieve. In detail counts at squarefree \(d\) have remainder \(O(\prod_{r\mid d}\nu(r))\), where \(\nu(r)\le7\) counts excluded classes; a sieve level given by a small fixed power of \(X\) absorbs their total. Mertens for the fixed progressions gives the stated logarithm power.

The factorization arises because the coefficient polynomial \(4p^2-4p+1\) at excess four is a square. The corresponding polynomial at excess two is irreducible and gives the [other large-gap behavior](family-irreducibility.md). This argument does not locate an odd weird integer.

The input prime 577 passes all four full prime-factor restrictions. Its four values \((p+1)/2,2p-1,\Phi_3(p),\Phi_6(p)\) factor as \(17^2,1153,3\cdot19\cdot5851,7\cdot79\cdot601\), respectively. It is a sieve control.
