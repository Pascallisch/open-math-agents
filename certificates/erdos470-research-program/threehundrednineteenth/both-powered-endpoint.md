# Both odd powered heights at excess six, without a larger-prime scan

There is no \(N=m^2p^a q^b\) of excess six, with odd \(m\le10^8\), distinct odd primes \(p<q\) both coprime to \(m\), and both \(a,b\) odd and at least three. The endpoint below imposes no arbitrary cutoff on \(q,a,b\). Combined with the verified [one-singleton closure](../threehundredeighteenth/one-singleton-all-odd-heights.md), this excludes **all excess-six inputs with exactly two odd prime exponents and remaining square part \(m^2\), \(m\le10^8\)**. It says nothing about larger cores, other excesses or other numbers of odd exponents.

## Saturation, followed by the unique last prime

Write \(s=\sigma(m^2)\), \(d=2m^2-s\), \(P=p^a\). The core is deficient: if \(s\ge2m^2\), the fresh divisor-sum products give excess greater than six. The intermediate \(M=m^2P\) is likewise deficient, since a fresh \(q^b\) applied to a nondeficient \(M\) would give excess greater than six.

Saturate both prime factors. The condition \(I(N)>2\), where \(I=\sigma/N\), implies the strict smaller-base gate
\[
             s p^2>2m^2(p-1)^2 .
\]
It decreases on increasing \(p\) as a condition on \(p/(p-1)\), so the smaller prime has a finite integer endpoint. Let
\[
 A=dp-2m^2,\qquad C=2m^2(p-1),\qquad
 S=\sigma(M),\qquad D=2M-S>0 .
\]
Freshness implies \(A\ne0\), since \(p\nmid2m^2\). The exact intermediate identity is \((p-1)D=AP+s\). If \(A<0\), it gives a finite list \(P=p^a\le (s-1)/(-A)\).

For *any* actual intermediate power \(P\), the final equation has remainder
\[
       j=2M-Dq,\qquad jP_{b-1}(q)=D+6,\qquad
       P_{b-1}(q)=1+q+\cdots+q^{b-1}.
\]
This forces \(j>0\) and
\[
          0<\frac{2M}{D}-q=\frac jD
                     \le\frac{D+6}{D(q^2+q+1)}<1 .
\]
Hence \(q\) must be **exactly \(\lfloor2M/D\rfloor\)**, and an integral ratio \(2M/D\) is impossible. For this \(q\), if \(j\mid D+6\), the quotient \((D+6)/j\) must have every base-\(q\) digit equal to one and an odd digit count at least three. This tests all geometric heights, with no larger-prime scan or factorization step.

## The positive sign leaves only one exceptional endpoint

If \(A>0\), the full saturated numerator is \(B=C-Aq>0\), so \(q\le q_*=\lfloor(C-1)/A\rfloor\). Set \(B_*=C-Aq_*>0\). For \(q<q_*\) there is a uniform geometric bound on \(P\). Indeed
\((p-1)j=BP-sq\) and \(jq^2\le D+6\) give
\[
                 (Bq^2-A)P\le s(q^3+1)+6(p-1).
\]
As \(B\ge A+B_*>A\), we have \(Bq^2-A>B(q^2-1)\). Using \((q^3+1)/(q^2-1)=q+1/(q-1)<q_*\) yields the conservative cap
\[
            P\le \frac{s q_*+6(p-1)}{A+B_*}.
\]
Thus all these \(q\) are again handled by enumerating only geometric \(P\)'s and the unique final inverse. In particular even if the saturation cap \(q_*\) is huge, it is not used as a prime-sieve boundary.

For the single remaining endpoint \(q=q_*\), put \(Q=q^b\). The full equation is exactly
\[
      (B P-s q)(B Q-s p)
           =(p-1)(q-1)(2m^2s+6B)=R.
\]
Both factors are positive at a solution: for instance \(Q(BP-sq)=s pP+6(p-1)(q-1)-s>0\). At least one factor is at most \(\sqrt R\). Test the corresponding geometric \(P\) or \(Q\) in each orientation (including equality), recover its complementary factor by exact division, and test whether the other reconstructed power has the required odd height. This covers the remaining endpoint without factoring \(R\).

## A separate direct-\(q\) control

For the independent small-core check, the following broad bands allow literal \(q\) enumeration without using the unique-\(q\) inverse. If \(A>0\) and
\[
 q^2\ge2A,\qquad (p-1)q^2\ge2(s+6(p-1)),
\]
then \(q^2<D+6\) yields \(AP>(p-1)q^2/2\), while \(Bq^2-A\ge Bq^2/2\). Thus the earlier product inequality, and \(s+6(p-1)\le s q^3\) for \(q>p\ge3\), give \(Bq<8As/(p-1)\). Splitting at \(q=C/(2A)\) yields respectively
\[
 q<16As/(C(p-1))\quad\hbox{or}\quad 0<C/A-q<16As/(C(p-1)).
\]
Include both bands and all \(q\) below the square-root thresholds. This procedure then uses both geometric factor arms at every enumerated pair rather than the unique inverse. For \(A<0\) it uses each bounded intermediate \(P\) and enumerates \(p<q<2M/D\) with \(q^2<D+6\). These are intentionally different from the main replay's coverage mechanism.

## Verification and scope of the computation

The exact [C++/GMP replay](both-powered-excess6.cpp) checks all 49,203,397 deficient square cores \(m\le10^8\). It processed 166,353,967 admissible smaller primes, 9,486,123 ordered intermediate geometric prefixes, 17,068,058 individual saturation-endpoint pairs, and 1,914,341 smaller-factor geometric tests. The ten intermediate prefix computations requiring higher precision switched to GMP. Above-table final bases are retained without a primality claim if all integer conditions pass; any smaller-prime table overrun would be reported as open. Both candidate and open counts are zero.

Team Nonexistence independently audited the inequalities, the two-factor and floor inverses, both code paths and the unsigned-to-GMP transition. The director ran the full computation. A deliberately separate small square-core check uses a direct \(q\)-bound and exact power tests rather than the unique-\(q\) endpoint partition. It independently checks 2,460 deficient cores and 23,782 direct larger-prime tests through \(m\le5000\), with no candidate. No general conclusion about Erdős 470(i) follows just from this bounded-core result.
