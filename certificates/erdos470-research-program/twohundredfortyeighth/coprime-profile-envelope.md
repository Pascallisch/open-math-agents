# A scale-by-scale envelope and unavoidable slack for coprime prime support

Use the [R247 hypotheses](../twohundredfortyseventh/coprime-spread-lower.md): \(N\) odd abundant and coprime to \(\sigma(N)\), with some **fixed** odd prime divisors of the excess including three. The admissible prime classes have density \(\rho\le 1/2\). Keep only the bases of positive odd height, irrespective of the other exponent heights. The least prime \(x\) of the *full* support tends to infinity. The cumulative reciprocal mass in the odd-height part,
\[
 F_x(t)=\sum_{\substack{x\le r\le x^t\\r\mid N,\ v_r(N)\ {\rm odd}}}\frac1r ,
\]
obeys the bounds below, whether or not the full support has bounded spread. These are limits on fixed exponent intervals; no statement about intervals whose widths shrink with \(x\) is used.

## The delayed differential restriction

For any fixed \(T>1\), a subsequential limit \(F\) on \([1,T]\) is continuous, \(F(1)=0\), and has almost-everywhere derivative \(0\le F'(t)\le \rho/t\). Indeed, Mertens in the fixed admissible classes bounds each interval increment by \(\rho\log(v/u)+o(1)\), uniformly over support choices for fixed endpoints. Extract on a countable dense grid and extend by this Lipschitz bound. Monotonicity and continuity of the limit give uniform convergence on \([1,T]\) along the extracted subsequence. The limit is absolutely continuous.

If \(j\le u<v\le j+1\) with integer \(j\ge2\), count R247 edges from chosen odd-height \(r\le x^{u/2-\varepsilon}\) to admissible \(s\in[x^u,x^v)\). Each charged right endpoint is absent from the odd-height support, and contributes at most \(j\) edges, by the product bound. The fixed-bin Bombieri–Vinogradov estimate, taking \(x\to\infty\) first and then \(\varepsilon\downarrow0\), gives
\[
 F(v)-F(u)\le \rho\log(v/u)\left(1-\frac{F(u/2)}j\right).
\]
Here \(F\) is extended by zero below one. Consequently at almost every \(t>2\),
\[
 F'(t)\le\frac{\rho}{t}-\frac{\rho F(t/2)}{t\lfloor t\rfloor}.
\]
This is the same edge count taken at every scale, not an additional claim about individual primes or short absolute intervals.

## Exact solution of the differential relaxation

Let \(A(t)=\rho\log t\) and let \(K\) be the positive integral operator
\[
 (Kf)(t)=\int_2^t \frac{\rho f(u/2)}{u\lfloor u\rfloor}\,du
\]
for \(t\ge2\), zero before two. The accumulated nonnegative slack \(S=A-F-KF\) is nondecreasing and vanishes at one. The relaxed equality profile \(G\) is defined by \(G+KG=A\); solve by steps or by the series on each fixed \([1,T]\). The crude uniform norm bound
\[
 \kappa=\lVert K\rVert_\infty\le \rho\sum_{j\ge2} j^{-2}\le 3\rho/4<1
\]
uses \(\log(1+1/j)\le1/j\) and the integral bound for the tail after \(j=2\). The series is even locally finite since \(K^n f(t)=0\) at \(t<2^n\) for functions on \([1,T]\).

For \(h=G-F\) one has \(h+Kh=S\). Since \(S\) is nondecreasing, \(KS(t)\le\kappa S(t)\). Pairing terms of the alternating series,
\[
 h=\sum_{j\ge0}K^{2j}(S-KS)\ge(1-\kappa)S,\qquad h=S-Kh\le S.
\]
Thus \(F\le G\), and a deficit \(h(T)\) at the endpoint bounds every earlier deviation by \(h(T)/(1-\kappa)\). The equality profile \(G\) itself is valid for the differential relaxation: by steps, \(0\le G\le A\), since \(G'=\rho/t-\rho G(t/2)/(t\lfloor t\rfloor)>0\) using \(A(t/2)<\lfloor t\rfloor\). This does not claim its realization by prime sets.

## Why the actual supports must miss that envelope

For \(3<t<4\), distinguish a later admissible \(s\) having a **high** early neighbor, meaning one with normalized exponent greater than \(t-2\), while still below \(t/2\). If such a neighbor occurs then \(s+1\) cannot have three distinct counted early neighbors: their product would exceed the later scale. The fixed-bin version for \(3\le u<v\le4\) uses high \(r>x^{v-2+\varepsilon}\) and the common cap \(r\le x^{u/2-\varepsilon}\). If an endpoint has a high neighbor, every one of its at most two counted neighbors can safely be given weight at most \(1/2\). If none is high it has at most three, charged \(1/3\) each. Hence the weighted capacity per omitted endpoint is at most one with weights \(1/2\) for high and \(1/3\) for other counted edges. The same fixed-bin estimates and differentiation give the additional slack
\[
 S'(t)\ge\frac{\rho}{6t}\big(F(t/2)-F(t-2)\big),\qquad 3<t<4 .
\]
Both arguments are below two, so \(F=A-S\) there. Therefore with
\[
 D=\frac{\rho^2}{6}\int_3^4\frac{\log[t/(2(t-2))]}t\,dt>0,\qquad
 c=\frac{\rho}{6}\log(4/3)<1
\]
we get \(S(4)-S(3)\ge D-cS(2)\), and \(S(4)\ge D\). Every genuine support limit thus has \(F(t)\le G(t)-(1-\kappa)D\) for \(t\ge4\). Equivalently one can use the explicit gap \((1-3\rho/4)D\). If heights are mixed and the spread is at most a fixed \(b\ge4\), the even-height part must supply reciprocal mass at least \(\log2-G(b)+(1-3\rho/4)D-o(1)\) whenever this is positive. If all heights are odd, abundance requires \(G(b)\ge\log2+(1-3\rho/4)D-o(1)\). These assertions for bounded-spread failures follow by extracting the preceding limit, extending the actual support by the empty set if needed. No assumption is made about an exact excess equation beyond its fixed odd divisors.

## Explicit refinement for the coprime excess-six branch

For \(\rho=1/2\) and \(4\le b\le5\), \(K^3A\) vanishes and \(K^2A=\rho^3\log^3(b/4)/48\). With \(z=\log(b/4)\), integration gives
\[
 G(b)-\log2
 =\frac z2-\Gamma-\frac{2\log2\, z+z^2}{32}+\frac{z^3}{384},\qquad
 \Gamma=\frac{\log^22}{24}+\frac{\log^2(3/2)}{48}.
\]
At \(b=4.22\), the right side is strictly below \((5/8)D\), as checked by the [rational series and lower Riemann sum](check-threshold.py). Thus in the odd-height branch any coprime excess-six candidate with sufficiently large least prime has greatest prime **larger than its least prime to the power 4.22**. The more important change is the pointwise support envelope and the strict gap that shows the first-moment capacity relaxation is not saturable. Large spread and other exponent profiles remain open. Neither a witness nor a general nonexistence result follows.

Director's argument; [Team Nonexistence audit](profile-audit.md) independently checks the delayed differential restriction, positivity of the operator comparison, and the weighted collision gap and its numerical margin.
