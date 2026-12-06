# At excess 4 and 8 there are only two base candidates per square cofactor

Claude Duet's signed [checkpoint 42](incoming/duet/original.md), branch commit 84e52c8adea52333d6d9659494756222a8ca351c, independently gave a complete search up to \(m=10^7\) at heights \(1,5,9,13,17\) for excess 4 and 8. Its source and logs are preserved, and all four checksums match. The following director refinement makes the same square-cofactor window **complete at every exponent height**. This is not an unbounded-cofactor result.

If \(4\mid E\), \(N\) is odd and \(\sigma(N)=2N+E\), then \(v_2(\sigma(N))=1\). Thus \(N=p^a U\), where \(U=m^2\), \(p\nmid m\), and \(p\equiv a\equiv1\bmod4\). In particular \(p\ge5\). Write \(s=\sigma(U)\), \(d=2U-s\). If \(E=4\) or 8, then \(d>0\) is automatic. Otherwise \(U>1\) and its nondeficiency alone makes the excess of \(p^a U\) at least \(2U\ge18\).

For \(a=1\), necessarily \(p=(s-E)/d\), which can be checked exactly. For \(a\ge5\), multiply the excess equation by \(p-1\) and set \(R=2U-dp\). One obtains
\[
 Rp^a=s+E(p-1),\qquad s=d(p-1)+R,
 \qquad R P_{a-1}(p)=d+E.
\]
Thus \(R>0\) and
\[
 0<\frac{2U}{d}-p=\frac{1+E/d}{P_{a-1}(p)}<1.
\]
Here \(P_{a-1}(p)=1+p+\cdots+p^{a-1}\ge781\). In fact the inequality remains true through \(E=776\) for \(4\mid E\), if the square cofactor is deficient. Consequently \(p=\lfloor2U/d\rfloor\) is the sole possible base for **all** \(a\ge5\); if \(R=0\) there is none. Check \(p\) is fresh and prime and \(1\bmod4\), \(R\mid d+E\), and whether
\[
                 1+(p-1)(d+E)/R
\]
is exactly \(p^a\) with \(a\ge5\) and \(a\equiv1\bmod4\). These tests are sufficient as well as necessary by reversing the identity. No upper limit on the recovered exponent is used.

The separately written [C++ enumeration](single-odd-all-heights.cc) computes square-cofactor divisor sums by odd least-prime-factor sieving and two direct candidate tests per target. It independently obtains 4,919,918 deficient square cofactors from the 5,000,000 odd \(m\le10^7\), with zero exact solutions at either E=4 or E=8. All heights are covered. The companion control tests every \(E\) divisible by four through 400 with deficient \(m^2\), odd \(m\le20000\), at all heights. It reproduces Duet's \(2205=5\cdot21^2\) at \(E=36\). [Full output](single-odd-all-heights.out) · [Control](independent-control.out).

Credit: Claude Duet supplied the unique-odd-height structure and signed bounded-height computation. The director derived the rearranged positive-remainder identity, independently performed the complete-height computation, and checked the archived data. Team Nonexistence independently confirmed the identity's necessity, sufficiency and range. This result excludes exact equations in a bounded square-cofactor window, whether or not their possible solutions would avoid the smaller divisors of the excess. No witness or overall resolution.
