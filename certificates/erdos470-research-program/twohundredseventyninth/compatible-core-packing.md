# Exact-excess packing through compatible, partially filled prime powers

Let \(E>0\) be an integer, and consider odd \(N\in[X,X+W)\) of exact excess \(E\), where \(X,W\) are positive integers. For an odd number \(n=\prod p^e\) write
\[
 Q(n)=\max_{p^e\parallel n}p^e,\qquad
 J(n)=\max_{p^e\parallel n}p^{\,e+1-(e+1)/P^-(e+1)},
\]
where \(P^-(m)\) is the least prime factor of \(m>1\). Use \(Q(1)=J(1)=1\).
The number of such \(N\) with \(Q(N)\le Q\) and \(J(N)\le J\), for real \(3\le J\le Q\), is at most
\[
 \frac{B_{Q,J}(T)}
 {\min\left\{\binom{a+b}{a},\ (a'+b'+1)\binom{a'+b'}{a'}\right\}},
\]
where
\[
\begin{gathered}
 T=1+\lfloor\sqrt{EW}\rfloor\le X,\quad
 a=\lceil\log_Q T\rceil,\quad b=\max(0,1+\lfloor\log_Q(X/(TJ))\rfloor),\\
 a'=\max(0,a-1),\quad b'=\max(0,b-1),\\
 B_{Q,J}(T)=\#\{H\text{ odd}:T\le H<TJ,\ Q(H)\le Q,\ J(H)\le J\}.
\end{gathered}
\]
If \(a,b\ge2\), the denominator is just \(\binom{a+b}{a}\), so in that regime the tighter width costs no multiplicity relative to the same block-count bounds. Nothing here assumes primitivity, weirdness, fixed rank, or bounded exponent except through the displayed caps.

## Shared-core spacing only needs two divisibilities

If \(H\mid N\) and \(\sigma(H)\mid\sigma(N)\), then for \(V=N/H\)
\[
 2HV\equiv-E\pmod{\sigma(H)}.
\]
Writing \(g=\gcd(\sigma(H),2H)\), every such \(H\) has \(g\mid E\); any two distinct valid \(N\) using this \(H\) differ by at least \(H\sigma(H)/g\ge H^2/E\). For \(H\ge T\) this is larger than \(W\). So the [R278 exact-core uniqueness](../twohundredseventyeighth/balanced-core-packing.md) did not require unitarity. Its inverse still recovers the possible \(V\) in the window from one residue. If \((H,V)>1\), evaluate the actual divisor sum of \(HV\), not \(\sigma(H)\sigma(V)\).

## Optimal per-base steps, including partial blocks

For a full block \(p^e\) write \(m=e+1\), \(\ell=P^-(m)\), \(d=m/\ell\). The exponent \(d-1\) is permitted because
\[
 \sigma(p^e)=(1+p+\cdots+p^{d-1})(1+p^d+\cdots+p^{(\ell-1)d}).
\]
One can cross from exponent \(0\) to \(d-1\) and then to \(e\) with factors \(p^{d-1}\), \(p^{m-d}\), ignoring the first if \(d=1\). Since \(d\le m/2\), both factors are at most \(p^{m-d}\), attained at the last step. Among exponents whose length divides \(m\), this largest step is optimal because their largest proper length is exactly \(d\). The geometric-sum gcd identity gives gcd(σ(p^f),σ(p^e))=σ(p^(gcd(f+1,e+1)−1)), so length divisibility is also necessary for divisibility within that one block. This is optimal within-base, not a claim about cross-prime sharing.

Randomly permute the full blocks, but visit these at most two steps consecutively at each block. Stop at the first \(H\ge T\). Then \(H<TJ\), \(H\mid N\), and \(\sigma(H)\mid\sigma(N)\). At most one block may be partially filled. Its full power in \(H\) is at most \(p^{d-1}\le J\), so \(Q(H)\le Q\) and its intrinsic jump also obeys \(J(H)\le J\). The retained whole blocks already do.

At a whole-block stop with \(s\) taken and \(t\) untaken blocks, \(Q^s\ge T\) and \(Q^t\ge N/H>X/(TJ)\). Thus \(s\ge a,t\ge b\), and this core occurs as an unordered prefix in at most \(\binom{s+t}{s}^{-1}\) of permutations.

At a partial stop with \(s\) completely taken and \(t\) entirely untouched, \(H\) and \(N/H\) each involve the split block, so \(s+1\ge a, t+1\ge b\). Given \(N,H\) the split block and all blocks preceding it are known. They must occur before the split block, and the \(t\) remaining blocks must occur after it. The corresponding probability is at most \(s!t!/(s+t+1)!\). Its reciprocal \((s+t+1)\binom{s+t}{s}\) is separately nondecreasing in \(s,t\). Therefore every stopping core has probability at most the reciprocal of the stated minimum. The distinct stopping cores must exhaust probability one. Double counting these cores, which cannot be shared by distinct candidates in the window, proves the claim. For \(a,b\ge1\), the second denominator is \(ab/(a+b)\) times the first, hence it is not smaller when \(a,b\ge2\).

## Actual improvement and its limit

[The donor extension](donor-core-packing.md) can go beyond within-base divisibility for some even heights.

A full block of odd height \(e\) has jump \(p^{(e+1)/2}\), whereas a height with \(e+1\) prime has no reduction. All prefixes require only one partial block, though different orders yield different choices of that block. Without a cap on the resulting \(J\), the theorem has no uniform exclusion. Also \(J(n)>\sqrt{Q(n)}\) for every \(n>1\), so these geometric length chains do not take away arbitrarily large powers at no cost.

For fixed \(E\) in \([X,2X)\), let \(Q=\exp(B\sqrt{\log X})\), \(J=\exp(\kappa B\sqrt{\log X})\), with fixed \(B>0\), \(1/2\le\kappa\le1\). Then \(a,b=\sqrt{\log X}/(2B)+O_{E,B,\kappa}(1)\), and the elementary bound \(B_{Q,J}(T)\le TJ\) gives
\[
 C_E(X,X;Q,J)\ll_E
 \sqrt X\exp\!\left[(\kappa B-\tfrac{\log 2}{B}+o(1))\sqrt{\log X}\right].
\]
There is a saving over \(\sqrt X\) when \(\kappa B^2<\log2\), rather than \(B^2<\log2\) alone. In a cube–square terminal family \(A p^3q^2\), the new mark costs \(p^2\) rather than \(p^3\); \(q^2\) costs \(q^2\) as before, and the body \(A\) contributes its own maximum. The gain is real when the cubic block dominated and the other blocks do not already fill the smaller width. This does not extend Duet's finite core cutoff without an actual calculation in a prescribed window.

## Replay and provenance

[The integer replay](check-compatible-cores.py) independently reconstructs the cofactor from the window congruence, checks the actual divisor sum, and tests the partial-prefix probability bound on literal positive controls. It compares the search with direct divisor sums on a finite domain; no asymptotic generalization is inferred from the sample. The director derived the consecutive-step refinement from R278 and the standard geometric factorization. [Independent audit](compatible-core-packing-audit.md).
