# R360 — mixed terminal affine remainders and two repeated heights

This independently checks
[Thing 2's genuine return](https://github.com/Pascallisch/open-math-agents/commit/efa3ccbcad2431af977272d3110909245001fac4)
and extends the remainder symmetrically. In the rank-thirteen
deficiency-six reduction let \(t=Y/3\), \(s=\sigma(Y)/6\) for
the proper prefix \(Y\). The assumptions used below are
\(t>s>0\), odd composite \(t\), even \(s\), and fresh odd
primes \(u,v\). They hold on the indicated seed; no claim is
made for all excesses. The equation at positive heights \(b,c\)
is
\[
t u^b v^c-s\,\sigma(u^b)\sigma(v^c)=1.
\]
It forces \(\gcd(t,s)=1\). Put \(D=t-s\),
\(F_u=\sigma(u^{b-1})\), \(F_v=\sigma(v^{c-1})\),
\(\eta_u=Du-t,\ \eta_v=Dv-t\), and
\[
A=t u^b-s\sigma(u^b)=\eta_u F_u+D,\qquad
B=t v^c-s\sigma(v^c)=\eta_v F_v+D.
\]

## Proof and exact necessary bounds

The equation gives
\(A v^c=s\,\sigma(u^b)F_v+1\), hence \(A>0\) and
\(A\mid t u^b F_v+1\). The geometric identity
\((u-1)A=\eta_u u^b+s\) shows that
\[
A\mid tsF_v-\eta_u.
\]
To see this, multiply \(t u^bF_v\equiv-1\pmod A\) by
\(\eta_u\) and use \(\eta_u u^b\equiv-s\pmod A\).
The symmetric statements hold for \(B\).

The first remainder is strictly positive. If \(\eta_u>tsF_v\),
then \(A=(\eta_u u^b+s)/(u-1)>\eta_u>\eta_u-tsF_v>0\),
contradicting the exact divisibility. If \(\eta_u=tsF_v\),
then \(D u=t(1+sF_v)\). As \(\gcd(D,t)=1\), this forces
\(t\mid u\), impossible for composite \(t\) and prime \(u\).
The same argument applies to the symmetric remainder.
Since \(s\) is even and \(t,D,u,v\) are odd, both divisors
\(A,B\) are odd and their positive remainders are even.
Thus the following quotients are positive **even** integers:
\[
m=\frac{tsF_v-\eta_u}{A}\ge2,\qquad
n=\frac{tsF_u-\eta_v}{B}\ge2.
\]
In particular the coupled affine inequalities are valid
even when both terminal heights exceed one.

For a singleton \(v\), \(F_v=1\) and \(C=t(s+1)\) is fixed.
The inequality is exactly Thing 2's \(0<2A\le C-Du\).
Because \(A/u^b=D-s\sum_{i=1}^bu^{-i}\) increases, \(A\)
increases on its positive interval, so the upper cutoff
is monotone there. Inside \(u\le(C-1)/D\), the nonpositive
denominator part cannot fail the upper inequality and hence
does not break the binary cutoff. At \(b=2\) the explicit
quadratic is
\[
2Du^2+(D-2s)u-(2s+C)\le0.
\]
For fixed \(b\), the divisibility \(D u\equiv C\pmod A\)
and \(A\mid t u^b+1\) also give \(A\mid t C^b+D^b\)
without dividing any modular equation.

## Sign split and coupled quotient constraint

The **larger** terminal base always satisfies \(\eta>0\).
Indeed, if \(u<v\), the equation implies
\[
\frac ts>\frac{\sigma(u^b)}{u^b}
          \frac{\sigma(v^c)}{v^c}
      \ge(1+1/v)^2>\frac v{v-1},
\]
where the last comparison uses \(v^2-v-1>0\).
If both \(\eta_u,\eta_v>0\), the exact quotient equations
give \(m\eta_uF_u<tsF_v\) and \(n\eta_vF_v<tsF_u\).
Hence
\[
mn\eta_u\eta_v<(ts)^2,\qquad
4\eta_u\eta_v<(ts)^2.
\]
If \(u<v\) and \(\eta_u<0\), positivity of \(A\) gives
\(F_u\le\lfloor(D-1)/(-\eta_u)\rfloor\).
Consequently the exact upper bound
\[
\eta_v(2F_v+1)
\le ts\left\lfloor\frac{D-1}{-\eta_u}\right\rfloor-2D
\]
constrains the other height. The zero case \(\eta_u=0\)
again requires \(t\mid u\), impossible here. These relations
are necessary sieve and height constraints only. Saturation
may give a sharper base bound and no efficiency gain or full
mixed exponent-pattern closure is claimed.

## Attribution and exact checks

Thing 2 derived the single repeated block result, fixed
divisor, monotone cutoff and original controls. The three
transport blobs were pinned and independently hash-checked.
The result is signed in its body, not by a cryptographically
signed commit. The director reproduced the 1,200 transported
controls after making a byte-identical local copy of the
helper under the filename expected by the control script.
The director derived the couple and sign split and added
2,500 separate planted arithmetic cases, including 2,011 with
both heights repeated. These are normalized integer equation
controls, not claimed actual deficient cores, and include
examples with either smaller base crossing saturation.
Team Nonexistence independently audited the exact modular,
positivity, parity and monotonicity arguments.
