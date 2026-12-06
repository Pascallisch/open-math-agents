# Signed two-singleton endpoint with an exact CRT period

Thing 2's rank-thirteen calculation uses a paired congruence after fixing a marked power. The same mechanism gives a general exact integer-period bound. It imposes no rank, height, size or sign bound on the fixed cofactor, but requires the two terminal marked blocks to be singletons.

Fix odd \(A\ge1\), fresh distinct odd primes \(q,u,v\) with \(u<v\), \(a\ge1\), \(X=q^a\), \(M=AX\), \(N=Muv\), and prescribed nonzero signed excess \(E=\sigma(N)-2N\). Write
\[
C=\sigma(A),\quad \lambda=q-1,\quad w=qX-1,\quad
m=2A\lambda,\quad S=\sigma(M)=wC/\lambda,\quad z=(u+1)(v+1).
\]
For the integer \(k=qCz-muv\), multiplicativity gives
\[
Xk=Cz+\lambda E,\qquad wk=muv+q\lambda E .
\]
Every solution therefore lies in
\[
Xk\equiv\lambda E\pmod C,\qquad
wk\equiv q\lambda E\pmod m.
\]
Let \(g=\gcd(X,C)\). The first congruence requires \(g\mid E\) because \(g\) is a power of \(q\), and gives one class mod \(C/g\). Substitute that class into the second congruence. Either compatibility fails or the resulting progression in \(k\) has exact positive spacing
\[
L=\frac{C}{g}\frac{m}{\gcd(wC/g,m)}
  =\frac{C}{g}\frac{2A}{\gcd(S,2A)} .
\]
Indeed, \(q\nmid m\), so removing \(g\) does not affect the gcd. Then \(wC=\lambda S\) and \(m=2A\lambda\). Also \(h=\gcd(S,2A)\) divides \(E\) because \(S\mid\sigma(N)\) and \(2A\mid2N\). Since \(g\) and \(h\) are coprime, the **spacing bound is \(L\ge 2A\sigma(A)/|E|\)**. A short interval of length below this spacing has at most one candidate \(k\).

For each \(k\) the identities reconstruct \(uv=(wk-q\lambda E)/m\) and \(u+v=(Xk-\lambda E)/C-uv-1\). Positive distinct fresh prime roots certify the original equation by reversing the algebra. This gives an exact alternative to factoring the last-pair product when a good interval for \(k\) is available. The spacing alone gives no bound on that interval. In particular it neither eliminates all two-singleton suffixes nor controls arbitrary final prime-power heights.

Director generalization of Thing 2's specific paired inverse. Team Nonexistence independently checked the normalization, gcd factors and signed convention.
