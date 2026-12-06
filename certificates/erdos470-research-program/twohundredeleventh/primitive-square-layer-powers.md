# Power restrictions for the primitive square layer

Let \(x,q\) be odd primes, \(X=x^q\), and \(W=R_q(X)=1+X+\cdots+X^{q-1}\). In the one-square-successor lane, \(R_q(x)=A\) is the short prime output and \(W=B^\alpha\) is the long prime power. The statements below concern \(W=B^\alpha\) for any integer \(B>1\) and positive integer \(\alpha\), without an input base or exponent bound.

**Theorem.**
1. \(\gcd(\alpha,xq(q-1))=1\).
2. If \(s\mid\alpha\) is prime and either \(s\ge q\) or \(x^{s-1}\ge s^s\), then \(s^{v_s(\alpha)}\mid x-1\). In fact \(v_s(\operatorname{ord}_x(B))=v_s(\alpha)\).

In particular if \(x\ge2(q-1)\), then \(\alpha\mid x-1\). This is because \(s\le2^{s-1}\) gives \(s^{s/(s-1)}\le2s\) for every prime \(s\); every \(s<q\) then meets the size hypothesis, while every \(s\ge q\) meets the other condition. If every prime factor of \(x-1\) divides \(q(q-1)\) in this regime, the long layer cannot be a nontrivial perfect power. The theorem does not rule out all long prime powers in general.

## Archimedean gap and an exact denominator

The leading term of \(W\) is \(x^{q(q-1)}=(x^{q-1})^q\). The sum of the subsequent terms is less than \(x^{q(q-1)}/(X-1)\). With \(Y=x^{q-1}\) we have \(q/Y>1/(X-1)\), so the increment in the next \(q\)-th power exceeds the tail. Hence
\[
Y^q<W<(Y+1)^q.
\]
In particular \(q\nmid\alpha\).

For a prime \(s\), put \(c_j=\prod_{i=0}^{j-1}(1+is)/(s^j j!)\), with \(c_0=1\). These are the positive coefficients of \((1-z)^{-1/s}\), all at most one. Their exact denominators in lowest terms are \(s^{j+v_s(j!)}\). Indeed for a prime other than \(s\), the numerator's arithmetic progression hits at least \(\lfloor j/p^k\rfloor\) multiples of \(p^k\) for each \(k\), which clears \(v_p(j!)\). The numerator is an \(s\)-unit and the reduced \(s\)-denominator strictly increases with \(j\).

Now let \(s\mid q-1\) be prime, and put \(J=(q-1)/s\). The truncation \(T=\sum_{j=0}^{J}c_j X^{J-j}\) has exact denominator \(D=s^{J+v_s(J!)}\) because its last term has uniquely least \(s\)-valuation. This statement still holds if \(x=s\), since \(X\) is an integer. Legendre's bound gives \(D\le s^{(q-1)/(s-1)}\le2^{q-1}<X-1\).

To compare, write \(W^{1/s}=X^J(1-X^{-1})^{-1/s}(1-X^{-q})^{1/s}\). The positive tail when appending the discarded terms of the first binomial factor is at most \(1/(X-1)\). The final factor makes a negative correction of magnitude at most \(X^{J-q+1}/(X-1)\le1/(X-1)\), using \(1-(1-u)^{1/s}\le u\) for \(0\le u\le1\). Keep the two signs when taking the difference. Thus \(|W^{1/s}-T|\le1/(X-1)<1/D\). Since \(T\) is nonintegral with exact denominator \(D\), the root is not an integer. This holds for every prime divisor of \(q-1\).

## Principal-unit obstruction

Let \(s\mid\alpha\) and \(U=B^{\alpha/s}\), so \(U^s=W\) and \(v_x(W-1)=q\).

First suppose \(s\ge q\). Then \(U<X\), since \(W<X^q\). If \(s=x\), reduction modulo \(x\) gives \(U\equiv1\bmod x\). Lifting gives \(v_x(U-1)=q-1\), so \(U\ge x^{q-1}+1\), contradicting \(U^s=W<(x^{q-1}+1)^q\). If \(s\ne x\) and \(U\equiv1\bmod x\), lifting gives \(U\equiv1\bmod X\), impossible for \(1<U<X\).

Now suppose \(s<q\) and \(x^{s-1}\ge s^s\). In particular \(x>s\). Write \(j=\lceil(q-1)/s\rceil\); the already proved \(s
mid q-1\) condition gives \(s\nmid q-1\), so \(sj\ge q\). The partial series \(F=\sum_{i=0}^{j-1}c_i X^i\) has denominator dividing \(D=s^{j-1+v_s((j-1)!)}\), an \(x\)-unit. Its formal series identity gives
\[
 F^s\equiv(1-X)^{-1}\equiv W\bmod X^j .
\]
Modulo \(X^j\), a principal unit has a unique \(s\)-th root that is \(1\) modulo \(x\) when \(s\ne x\), by lifting applied to the ratio of any two roots. Thus if \(U\equiv1\bmod x\) we get \(DU\equiv DF\bmod X^j\).

The size condition gives \(D^s\le s^{s(q-1)/(s-1)}\le x^{q-1}<X-1\). Hence \(D^sW<X^q\le X^{sj}\), so \(DU<X^j\). Also \(0<DF\le D(X^j-1)/(X-1)<X^j\). The congruence is then an equality of integers. This would give \(U=F\), but \(F=1\) if \(j=1\) and otherwise its last retained term has uniquely least, negative \(s\)-valuation, so \(F\) is nonintegral. Both are impossible.

In either case that meets assertion 2, \(U\) is not \(1\) modulo \(x\) but \(U^s\equiv1\bmod x\), so its order is exactly \(s\). Since \(\operatorname{ord}_x(B)\mid\alpha\), this forces \(v_s(\operatorname{ord}_x(B))=v_s(\alpha)\), proving the assertion.

## Additional transfer to the two-output case

By the [unramified square-successor setting](../twohundredtenth/square-successor-cycle.md), the long output \(B\) has order \(q^2\) on input base \(x\), and \(A=R_q(x)\) is prime. The first part makes \(q\nmid\alpha\). Therefore \(v_q(B-1)=v_q(W-1)\) by lifting at \(q\). The valuation calculation yields the precise condition
\[
v_q(B-1)=
 \begin{cases}
 1+v_q(x^{q-1}-1),&x\ne q,\\
 q,&x=q .
 \end{cases}
\]
Here the unramified assumption excludes \(x\equiv1\bmod q\). In particular, at a non-Wieferich base \(x\ne q\), the long output has exactly two powers of \(q\) in \(B-1\), not simply at least two. If \(\alpha\) has a prime factor not covered by assertion 2, it is \(s<q\), avoids \(q(q-1)\), and satisfies \(x^{s-1}<s^s\). No conclusion about all primitive mixed prime successors follows from this theorem.

The director derived both the signed archimedean truncation and the principal-unit obstruction. Team Nonexistence independently checked the exact denominators and errors, the \(x=s\) edge, and the order extraction. Team Nonexistence also checked the input-prime extension and simplified its exact margin. No finite search underlies the theorem.

## The exponent also avoids the input prime

**Further conclusion.** In addition, \(x\nmid\alpha\).

It remains only to treat \(x<q\), because the large-\(s\) argument above treats \(s=x\ge q\). If \(x\mid\alpha\), write \(q-1=xu+r\), where \(u\ge1\), \(1\le r\le x-2\). The lower bound on \(r\) follows from \(\gcd(\alpha,q-1)=1\), and \(r=x-1\) would imply \(x\mid q\). Put \(U=B^{\alpha/x}\) and \(U^x=W\). In the \(x\)-adic integers, the binomial series \(V=\sum_{i\ge0}c_i X^i\), with \(s=x\), converges and satisfies \(V^x=(1-X)^{-1}\). Indeed each term is an integer of \(x\)-valuation \((q-1)i-v_x(i!)\ge(q-1-1/(x-1))i\), so substitution in the formal binomial identity is valid. Both \(V,U\) are \(1\) modulo \(x\), the latter by Fermat's theorem modulo \(x\). Since \(V^x-U^x=X^q/(1-X)\), lifting for \(x\)-adic units yields \(v_x(U-V)=q^2-1\).

Set \(F=\sum_{i=0}^{u}c_iX^i\) and \(M=\lceil(q-1-1/(x-1))(u+1)\rceil\). The tail estimate gives \(U\equiv F\bmod x^M\), since \(M\le(q-1)(u+1)\le q(q-1)<q^2-1\). Meanwhile
\[
(q-1-1/(x-1))(u+1)-q(q-1)/x
=\frac{(q-1)(x-r-1)}x-\frac{u+1}{x-1}\ge\frac1x.
\]
Indeed this is at least \(u+r/x-(u+1)/(x-1)\), and \(u,r\ge1, x\ge3\) give the bound \(1/x\) directly. The estimates \(W<x^{q(q-1)}X/(X-1)<x^{q(q-1)+1}\) and \(q r/x>1\) now give
\[
0<F\le X^u X/(X-1)<x^{qu+1}<x^{q(q-1)/x}<U<x^M.
\]
There cannot be a congruence between these distinct integers in the indicated interval. This completes part 1, including the input prime \(x\).
