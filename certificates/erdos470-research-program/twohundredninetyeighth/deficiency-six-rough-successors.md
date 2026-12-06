# Exact deficiency six forces logarithmically large fresh heights

This verifies and extends the actual [Thing 2 deficiency-six return](incoming/thing2/original.md), head da3445cf02168031b127c0dce53076fdb973d166. Its transport is unsigned and its body is attributable. Start from an odd \(H\) with \(\sigma(H)=2H-6\) in which 5 and 7 have odd heights. Mark any \(q^a\) other than those two blocks, let \(H=q^a U\), \(U=K Z^2\), and keep \(K\) fixed for the sieve. Then \(35\mid K\). If \(P_a(q)=1+q+\cdots+q^a\), multiplying the actual equation by \(q\) gives
\[
                         P_a(q)\mid 2U-6q.
\]
Thus for every odd \(\ell\nmid6K\) seeing \(q\) of exact order \(d>1\mid a+1\),
\[
       \chi_{3K}(\ell)=\left(\frac q\ell\right)
                      =(-1)^{(\ell-1)/d}.
\]
Note the positive sign in the character, from the negative excess. The derivation tests only exact orders, not inert primes accidentally ramified at the varying order itself.

## Verification of Thing 2's fixed-menu claim

For \(v_2(d)=0,1,2\), the vanishing mismatch conditions are respectively \(f(3K)\mid d\), \(f(-3K)\mid d\), and \(f(6K)\mid d\), by the same conductor restriction in [R295](../twohundredninetyfifth/twisted-output-sieve.md). Here \(f\) is the absolute fundamental discriminant of the square class. Every one of these conductors is divisible by 35; \(f(6K)\) also has 2-part eight, so cannot divide \(d\) in the third row. If \(v_2(d)\ge3\), the quadratic character has 2-part conductor at most eight, and a residue equal to 1 plus \(\operatorname{lcm}(d,f(3K))\) flips the right sign without changing the character. Thus **each primitive order costs a half dimension except possibly orders divisible by 35 but not by 4**. Among \(d>1\) dividing \(L_0=2^j m\), these exceptions number at most \((1+\mathbf1_{j>0})\tau(m/35)\) when \(35\mid m\), and zero otherwise. Every prime-power divisor of \(L_0\) costs a half, so at least \(\Omega(L_0)\) orders contribute. This gives the claimed fixed-\((K,L_0)\) upper sieve for eligible prime bases, without a bound on rank or the full height successor.

If the total squarefree kernel \(J\) is fixed and an even-height block is marked, then \(K=J\). Therefore every finite menu of odd witnesses \(v>1\mid a+1\) gives a reciprocal-summable union of possible even-block bases. A deficient fixed prefix \(B\) cannot have an arbitrarily rough extension \(H=BC\) of exact deficiency six with the same squarefree kernel if every fresh block uses that menu. The tail saturation product over such eligible primes above \(q\) tends uniformly to one, whereas \(I(H)=2-6/H\) tends to two along any hypothetical increasingly rough sequence. Here \(I(n)=\sigma(n)/n\).

## New adaptive restriction and quantitative height bound

Fix such a deficient odd \(B\) and its squarefree kernel \(J\) divisible by 35, with 5 and 7 of odd height. Let \(H=BC\) be a nontrivial unitary extension of exact deficiency six with the **same** kernel, and \(q=P^-(C)\) its least fresh prime. All new heights are then even. Put \(\gamma=2/I(B)>1\). For fixed \(0<\eta<1/2\) and all sufficiently large \(q\),
\[
                     \log C\gg_{B,J,\eta} q^\gamma(\log q)^\eta.
\]
Moreover such an extension cannot have every fresh height successor \(a+1\) with a prime divisor at most \((\log p)^\eta\) at base \(p\). In other words, if an extension is sufficiently rough, at least one of its successors has no prime factor below that logarithmic threshold. This applies to an *unbounded adaptive menu* and does not assume the whole successor itself is small.

The uniform growing-order argument in [R264](../twohundredsixtyfourth/composite-successor-sieve.md) applies to any fixed number \(J_0\) of nonexceptional odd orders \(v\le (\log X)^b\) for the fixed character \(\chi_{3J}\). Its proof uses only the half-density of the mismatching progressions. To see uniformity, start the extra order sieve above \(\exp((\log X)^\alpha)\) for a fixed small \(\alpha>0\); the modulus \(\operatorname{lcm}(f(3J),v)\) then lies in the Siegel–Walfisz range there. The disjoint exact-order classes supply exponent \(1+J_0(1-\alpha)/2\) in the prime-base upper bound. In particular each odd prime witness is nonexceptional, since its conductor would otherwise have to divide a prime despite being divisible by 35. The exact-order proof at \(\ell\equiv1\bmod v\) avoids any need to forbid a moving ramified \(\ell=v\).

On \([X,2X)\), the number of bases with at least one prime witness at most \(A\) is therefore \(O_{J,\epsilon}(XA/(\log X)^{3/2-\epsilon})\) when \(A\) is at most a fixed power of \(\log X\). Summing reciprocal mass on shells with \(A=(\log X)^\eta\) shows the union is summable for \(\eta<1/2\). The qualitative assertion follows from the same saturation argument as for a finite menu.

For the height estimate, from the exact signed deficiency,
\[
 \log I(C)=\log\gamma+O_{B}(1/q),\qquad
 \sum_{p\mid C}1/p\ge\log\gamma-O_B(1/q),
\]
using \(\log I(p^a)\le1/(p-1)\). Put \(X_0=e^{-4}q^\gamma\). The sum of reciprocals of **all** primes in \([q,X_0)\) is
\[
 \log\gamma-\frac{4}{\gamma\log q}+O_B((\log q)^{-2})
\]
by quantitative prime Mertens. Consequently there is at least \(c_B/\log q\) actual mass at primes above \(X_0\). On shell \(X_j=2^jX_0\), put \(A_j=(\log q)^\eta 2^{-j/2}\). By the uniform single-order estimate, the total reciprocal mass of marked bases with a prime witness at most \(A_j\) is \(O((\log q)^{\eta-3/2+\epsilon})=o(1/\log q)\) for \(\epsilon<1/2-\eta\). Shells with \(A_j<3\) contribute no such odd-prime witnesses. On each remaining high-mass block \(p^a\), \(a\ge A_j/2\) (trivial when the threshold is small), and hence \(a p\log p\gg_B q^\gamma(\log q)^{1+\eta}\). Multiply by \(1/p\) and sum over the surviving mass to obtain the height estimate.

### If every fresh successor is composite

Under that additional hypothesis the same conclusion holds for any fixed \(0<\eta<3/2\). For a low composite successor at most \(A_j\), a square prime divisor \(u^2\) gives two nonexceptional odd orders \(u,u^2\). A distinct pair \(u,v\) other than \(\{5,7\}\) gives three nonexceptional orders \(u,v,uv\). If neither choice exists, the successor is exactly 35, and the two fixed orders 5 and 7 suffice. The number of bases on a shell satisfying these low composite alternatives is
\[
 \ll X\left[\frac{A_j}{(\log X)^{5/2-\epsilon}}
       +\frac{\sqrt{A_j}}{(\log X)^{2-\epsilon}}
       +\frac{\mathbf1_{A_j\ge35}}{(\log X)^2}\right].
\]
The first and second terms are the uniform menus with the respective counts of possible witnesses. The last uses two fixed orders, for which the fixed-progression sieve gives the exact dimension two. After division by the shell scale \(X_j\), all three sums are \(o(1/\log q)\) for sufficiently small fixed \(\epsilon>0\); the last has only \(O(\log\log q)\) shells. All other blocks have \(a\ge A_j/2\), so the same height argument applies. This stronger statement is **not** claimed for tails allowing small prime successors.

All constants here are for fixed \(B,J,\eta\), potentially ineffective. This proof gives necessary height or support restrictions, not a finite pruning threshold without explicit constants, not a bound for growing kernels, and not nonexistence of odd weird numbers. Thing 2 supplied the signed deficiency-six transfer and finite-menu consequence. The director checked it and derived the adaptive and quantitative transfers; Team Nonexistence independently checked the arithmetic and sieve scope.

[Independent literal check](check-deficiency-six-transfer.py) · [Output](check-deficiency-six-transfer.out). Modulo arithmetic agrees in 348 exact weighted progression cells and a direct literal divisor-sum replay finds the same three actual deficiency-six marked controls as Thing 2. These are tests of the algebra and conductor table, not computations of the asymptotic constants.
