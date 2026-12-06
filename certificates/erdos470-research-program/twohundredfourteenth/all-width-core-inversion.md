# Recovering the deficient core at arbitrary prime spread

Let \(R\ge3\) and \(D>0\) be fixed, and let \(h=Ck\) with
\[
 d(C)=D,\qquad k=\prod_{i=1}^R p_i^{e_i},\qquad
 C<p_1<\cdots<p_R,\qquad |d(h)|\le D .
\]
Here \(C\) and the primes are odd, and the positive exponents are unrestricted. Put \(W=p_R-p_1\). For fixed \(R,D\), the result below applies to all sufficiently large \(C\), with an effective threshold.

**Theorem.** The ordered prime gaps \((p_i-p_1)\), the exponent classes \(1,2,\ge3\), and the one integer
\[
 F=D\left(\sum_i p_i+n_1+\binom R2\right)-2R^2 C,\qquad n_1=\#\{i:e_i=1\},
\]
determine \(C\) as the nearest integer to the unique zero of an explicit strictly decreasing rational function on a half-line. The logarithmic search and sign checks for this zero can use exact rational arithmetic. Its distance to the true \(C\) is \(O_{R,D}(W^{-2}+C^{-2})\). **There is no upper bound on \(W\)** and it need not be at most a multiple of \(\sqrt C\). This recovers the candidate core and exterior bases, not the exponent heights or their actual divisor-sum equation.

The previously proved [variance theorem](../nonexistence/all-rank-terminal-variance.md) still supplies \(F>0\) and \( (W+1)^2>p_1/(2DR)\). In particular \(W\to\infty\) for true large candidates. We do not need its upper bound on \(F\) in the proof. \(F\) need not be bounded independently of \(C\) for arbitrary widths. The [earlier quartic inverse](../twohundredthirteenth/critical-gap-inversion.md) gave an explicit formula in the critical \(\sqrt C\) window and did not establish global monotonicity.

## Scale and rational function

Set \(T=2R\), \(\eta_i=\mathbf1_{e_i\ge2}\), \(\kappa_i=\mathbf1_{e_i\ge3}\), and \(z_i=p_i-(\sum_jp_j)/R\), which the gap tuple determines. Form the rational offsets
\[
 x_i=D z_i +\frac{F-D(n_1+\binom R2)}R .
\]
For a true candidate \(x_i=Dp_i-TC\), and \(M=\max_i|x_i|\ge DW/2\). For the real variable \(t\), define
\[
 w_i(t)=Tt+x_i,\qquad u_i(t)=D/w_i(t),\qquad
 J(t)=\prod_i(1+u_i(t)+\eta_i u_i(t)^2+\kappa_i u_i(t)^3),
\]
\[
 A(t)=\frac{T^2t^2}{D}\left[J(t)-\frac{1}{1-D/(2t)}\right].
\]
Use the domain \(t\ge\max(D,2,t_0)\), \(w_i(t)\ge Dt/2\) for all \(i\), with \(t_0\) chosen below. It is a half-line since \(D<2T\). Indeed \(D\ge2R\) cannot occur in the stated family at sufficiently large \(C\): saturation and \(p_i\ge C+2\) give
\[
 2-I(h)\ge \frac{D/C-2R/(C+2)}{1-R/(C+2)}
 \ge \frac{4R}{C(C+2)} ,
\]
greater than \(D/(Ck)\le D/C^{R+1}\). Thus one may assume \(D<2R=T\). The constant \(t_0\) and all further thresholds are effective.

## A derivative controlled by the offsets, not their relative size

The reciprocal identity
\[
 \sum_i u_i=\frac{RD}{Tt}-\frac{D\sum x_i}{T^2t^2}
              +\frac{D}{T^2t^2}\sum_i \frac{x_i^2}{Tt+x_i}
\]
is exact. Write \(f_i=Tt/(Tt+x_i)\). The scaled quadratic terms of \(J\) are \(D(\sum_{i<j} f_i f_j+\sum_i\eta_i f_i^2)\); after subtracting their constant at \(f_i=1\), the constant terms of \(A\) are exactly \(-F\). Since \(f_i\le2T/D\) on the domain and \(f_i'=T x_i/(Tt+x_i)^2\), the derivative of the scaled quadratic terms is at most
\[
 K_2\sum_i \frac{|x_i|}{w_i(t)^2},
 \qquad K_2=2T^2(R+1).
\]
The scaled terms of \(J\) of degree at least three have derivative \(O_{R,D}(t^{-2})\): \(u_i\le2/t\), \(|u_i'/u_i|\le2T/(Dt)\), and their number and degree are bounded solely by \(R\). The corresponding scaled target tail is the rational \(T^2D^2/[8(t-D/2)]\), whose derivative is \(O_{R,D}(t^{-2})\).

Consequently complete the square term by term using \( -T x^2+K_2|x|\le -Tx^2/2+K_2^2/(2T)\). There is an effective \(K_*\) such that
\[
 A'(t)\le -\frac T2\sum_i\frac{x_i^2}{w_i(t)^2}+\frac{K_*}{t^2}
 \le -\frac T2\frac{M^2}{(Tt+M)^2}+\frac{K_*}{t^2}.
\]
Since \(Mt/(Tt+M)\ge\frac12\min(M/T,t)\), one may take \(t_0\ge\sqrt{16K_*/T}\) and require \(M\ge Tt_0\). Then throughout the half-line
\[
 A'(t)\le -\frac T4\frac{M^2}{(Tt+M)^2}<0 .
\]
For example valid explicit constants are
\[
 K_*=\frac{4R}{D^2}\frac{K_2^2}{2T}
       +8\cdot4^R\frac{T^2}{D}\left(2+\frac{6RT}{D}\right)
       +\frac{T^2D^2}{2},\qquad
 t_0=\max\{2,D,1+\lceil\sqrt{16K_*/T}\rceil\}.
\]
The middle term uses at most \(4^R\) index monomials, each of degree at most \(3R\), and \(t\ge2\). The inequality handles positive offsets even when \(x_i\gg t\); it does not bound their derivatives by a Taylor series in \(x_i/t\).

## Existence, rounding and effectivity

At the true \(C\), every discarded term of a block index is at degree at least four. Telescoping the product at \(p_i>C\) gives an error at most \(R2^R/C^4\). The exact terminal identity is
\[
 I(k)=\frac{1-d(h)/(2h)}{1-D/(2C)} .
\]
Since \(h>C^{R+1}\), its difference from the rational target is at most \(D/C^4\) for \(C\ge D\). Thus
\[
 |A(C)|\le K/C^2,\qquad K=(T^2/D)(R2^R+D).
\]
For a sufficiently large true \(C\), all of \([C-1,C+1]\) is in the derivative domain, since each actual \(p_i>C\) and its slope as a function of \(t\) is \(T/D\). Also \(M\) grows without bound by the earlier variance estimate. Put
\[
 \rho=\frac{8K(T(C+1)+M)^2}{T M^2 C^2}
       \le \frac{64KT}{M^2}+\frac{16K}{T C^2}.
\]
For large \(C,M\) we have \(\rho<1/2\). Across a distance \(\rho\) in either direction from \(C\), the derivative changes \(A\) by magnitude at least \(2K/C^2\). Hence the unique real zero lies within \(\rho\) of \(C\), which proves integer recovery. All thresholds can be enforced by the explicit constants and the old \(W\) lower bound. Neither the derivative estimate nor the terminal error uses an upper spread cutoff.

The half-line lower endpoint is \(\max(t_0,\max_i(-x_i)/(T-D/2))\). Because \(A(t)\to-F<0\), one can reject a strictly negative value at the left endpoint, otherwise bracket the zero by doubling, and bisect using rational signs. The root's rounding cell can be certified by comparison with a half-integer. If the root is exactly a half-integer, no integer meets the strict \(1/2\) guarantee. After rounding \(C\), compute
\[
 p_1=\frac{(2R^2C+F)/D-n_1-\binom R2-\sum_i(p_i-p_1)}{R}.
\]
The [reference implementation](recover-any-width.py) implements this filter with explicit domain checks. A candidate is not a certificate of the original divisor-sum identity.

The director used an exact derivative and cubic-index truncation to remove the relative-width restriction of R213. Team Nonexistence independently checked the derivative, the normalized residual and the bracketing, with uniqueness restricted to the stated large-\(t\) half-line. This remains an auxiliary inverse theorem, not a general representation theorem for abundant numbers or a resolution of Erdős 470(i).

## For sufficiently wide packets, the singleton mask is enough

In the branch \(W\ge L_0\sqrt C\) with \(L_0\) a sufficiently large effective constant depending on \(R,D\), one can instead omit every \(\kappa_i u_i^3\) term. The derivative proof is unchanged; the scaled remaining terms still have degree at least three before scaling. The true residual bound becomes \(K/C\), since the block index now starts losing terms of degree three. With the same derivative, the root lies within \(C\rho\le64KT C/M^2+16K/(TC)\). Consequently \(M^2>256KT C\) and \(C>64K/T\), together with the earlier domain conditions, give exact nearest-integer recovery using only the singleton-versus-repeated mask. These conditions follow eventually from a sufficiently large \(L_0\) because \(M\ge DW/2\). This is a separate optional simplification; the reference implementation uses the universally sufficient cubic truncation.
