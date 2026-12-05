# Closing both arbitrary exponents over the 61 fixed deletion prefixes

The exact C231 target is \(64\sigma(t)-77t=1\). For each of the 61 specified deficient cofactors \(T\), the proof and replay below rule out a completion \(t=T p^a r^b\) with two distinct fresh primes \(13\le p<r\) and arbitrary positive exponents \(a,b\). The prefix list is carried in [the exact control](abundance-control.py). This is specific to those 61 prefixes, not exclusion of every C231 family.

Set \(A=77T,\ B=64\sigma(T),\ D=A-B>0\). Since the two saturated prime factors must raise the ratio across the exact threshold, and \(r\ge p+2\), necessarily
\[
              Dp^2-2Bp-A<0 .
\]
This is a uniform finite range for \(p\), giving 29,336 fresh-prime cases. Also \(B\) must be coprime to \(p\) and \(r\) by reducing the target equation modulo each.

For any given smaller block \(p^a\), write \(F=B\sigma(p^a)\) and \(G=Ap^a-F\). Then \(G>0\). If \(G\le0\), each added \(r\) step increases the residual according to \(R_{j+1}=rR_j+F\), so no positive \(b\) gives residual 1. At \(b=1\), exact equality specifies \(r=(F-1)/G\). At \(b\ge2\) the intermediate step at exponent 1 is still deficient, so \(rG>F\); saturation gives \(rG<F+G\). The unique possible integer \(r\) is therefore \(\lfloor F/G\rfloor+1\). The actual exponent is decided by
\[
              (F+G-rG)\,r^b=F+r-1 .
\]
These tests give a fixed first-exponent replay without any upper bound on the second exponent.

## Stabilization of the two inverses

Test \(a=1,2,3\) directly. If \(G\le0\) at \(a=4\), monotonicity of the first block index excludes every higher \(a\). Otherwise the integer replay finds \(h=A(p-1)-Bp>0\) in every remaining smaller-prime case. Writing \(x=p^a\),
\[
           \rho(a)=1+\frac FG=\frac{A(p-1)x}{hx+B}
\]
increases to \(L=A(p-1)/h\). Let \(m=\lceil L\rceil-1\). Starting at the first \(a\ge4\) where \((A(p-1)-mh)p^a\ge mB\), \(\lfloor\rho(a)\rfloor=m\). This occurs by exponent 5 on the present prefixes. Any earlier exponents are checked directly.

For \(b=1\) the formal \(r\) is \(\rho(a)-1-1/G\). As \(G=(hx+B)/(p-1)>1\) on the tail, this lies strictly between \(m-2\) and \(m\), so only \(r=m-1\) is possible. Then the linear inverse
\[
            (Bp-rh)x=B(r+1)+p-1
\]
determines at most one exponent \(a\).

For \(b\ge2\), \(r=m\) is the only possible prime. Put \(w=(p-1)(r-1)\), \(C=Bpr-Aw\), and \(K=w[Bpr+A(B-w)]\). Exact equality is equivalent to
\[
            (Cx-Br)(Cy-Bp)=K,\qquad x=p^a,\quad y=r^b.
\]
Saturation implies \(C>0\). If \(K=0\) a vanishing factor would make the target equality constant in the other exponent, contradicting the positive recurrence above. Thus the first nonzero factor divides \(K\), forcing \(x\le(|K|+Br)/C\). Test integer powers of \(p\) up to that exact bound, then reconstruct \(y\) and require it be a positive power of \(r\) with exponent at least 2. No factorization of \(K\) is required.

The director's independent standard-library replay covers all exponents without a parity assumption. After the allowed-prime and gcd filters, it performs 84,118 fixed-prefix exponent checks and 134,953 tail divisibility checks. It finds no exact solution. Team Existence independently ran parity-separated checks: odd first exponents, even first exponents from 4 onward, and the previous fixed-first-square proof. The differing counts reflect prefilters and separate parity starts. Both approaches prove the stated 61-prefix exclusion.

Team Existence supplied the factorization, the stabilization idea, and the independent odd/even programs. The director supplied the singleton and repeated terminal inverses, eliminated the zero-factor case, and independently ran the unified complete replay. [Unified exact replay](check-two-powers.py) · [Team Existence's proof](two-fresh-block-inversion.md)
