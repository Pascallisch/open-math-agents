# Repeated prime factors of a divisor sum at fixed excess

Let N be odd and weird, E=σ(N)−2N>0, and r an odd prime. If r² divides σ(N), then

    r ≪_E N^(1/3).

The implied constant is effective. More explicitly, if r>16384(E+1)^4, then r³≤12(E+1)N. The result holds for every positive integer excess, at every rank and for arbitrary prime exponents. The scientific restriction is on repeated factors of the divisor sum. A prime of exponent one in σ(N) can evade this bound. The argument also applies to odd abundant N once one removes the explicit case N=hp with h perfect and p prime to h.

The director and Team Nonexistence independently obtained the cube-root bound for even shifts. The director extended it to odd shifts and gave the explicit inequality. Team Existence independently eliminated large repeated output primes when σ(N)/r² is bounded using two distinct supplying blocks. The odd-excess argument below uses only the even-exponent calculation.

## Proof

Choose any full odd prime power P=p^e in N whose divisor sum F=1+p+⋯+P is divisible by r, and write h=N/P. Then 3P/2≥F≥P. The integer

    K=(2h+Ep)/F

is positive because pP=(p−1)F+1 and F divides 2Ph+E. Multiplicativity gives σ(h)=KP−E(p−1). Reduction modulo p gives K≡2h≠0 mod p.

Suppose first that e≥2. Then p≤√F, so at r>16384(E+1)^4 one has Ep≤F/2 and h=(KF−Ep)/2≥KF/4. Thus N≥KF²/6 and N≥P²/4. For odd e≥3 factor F into the product (1+p+⋯+p^((e−1)/2))·(p^((e+1)/2)+1). Every odd prime divisor is at most p^((e+1)/2)≤P^(2/3), which gives N≥r³/4 immediately.

For even e, r²|F gives N≥r⁴/6. Otherwise r|σ(h), and multiplication by p gives

    K≡Ep(p−1) mod r.

The two sides are different integers since p∤K. If K≥r/2, then N≥r³/12. Otherwise Ep(p−1)≥r+K, since K−Ep(p−1) is a nonzero multiple of r smaller than r. For e≥4 this gives P≥p⁴>r²/E² and N>r⁴/(4E⁴). In the remaining case e=2 we have p(p−1)=F−2p−1, whence r divides the positive integer K+E(2p+1). Since K<r/2 and r>4E, p>r/(8E). Thus N>r⁴/(16384 E⁴). The assumed threshold gives the claimed cubic lower bound in every case.

If e=1, then E is necessarily even. Write E=2c and M=N+c. We have p=ur−1, h=vr+c for positive integers u,v, with u even. Indeed r|(p+1) and r|(h−c), and r>c. The case v=0 would give h=c perfect by multiplicativity, making N semiperfect. Since

    M=uvr²+(uc−v)r,

r²|M forces r|(uc−v). If v≠uc then uv≥r/c, giving N≥uvr²/2≥r³/(2c).

If v=uc, then h=c(ur+1), h=c(p+2), and σ(h)=2h−2c=2cur. To bound h from below, choose a prime power Q=q^f exactly dividing h whose divisor sum G is divisible by r. Write H=h/Q. If f=1, q≥r−1 and H≡−c mod r give h≥(r−1)(r−c)≥r²/4. If f≥2, the integer K'=(2H−2cq)/G cannot vanish since (q,H)=1. A negative value would force q²≤G<2cq, hence G<4c²<r, impossible. Thus H≥G/2 and h≥G²/3≥r²/3. In either case h≥r²/4 and p=h/c−2≥h/(2c) at our threshold. Therefore N≥r⁴/(32c), which suffices. For bounded r the asymptotic form follows by increasing the constant depending on E.

## Forbidden intervals even for a single output prime

Fix c>0, take σ(N)=2N+2c, and let r be any odd prime dividing M=N+c. Define λ=M/r². As r tends to infinity with λ bounded, every limit of λ belongs to the closed set

    {positive even integers}
       ∪ {j, j(1−1/p) : j positive, j≡1+c mod2, p an odd prime}.

Only containment is claimed. In particular, at every fixed excess 2c there are entire intervals in which a sufficiently large prime r cannot occur. The following two choices hold uniformly even when c varies. For r>1600(c+1)² one has

* c odd: 9r²/4≤N+c≤5r²/2 is impossible.
* c even: 5r²/4≤N+c≤7r²/4 is impossible.

Here is the quantitative argument. Suppose λ≤C and r>max(24c²,4C,2c+2). On a singleton block the previous u,v parametrization gives uv≤2C and |λ−uv|≤2C(c+1)/r. For odd e≥3 the bound h≥F/2−cp≥P/4 follows from P≥2r/3>16c². Since r≤P^(2/3), we have λ≥r/4, a contradiction.

For even e the odd F equals sr with s odd. Put b=(h+cp)/F. This is an integer since F is odd. We have b≥1 and b≡1+c mod2. Since p≤√F, h=bF−cp≥bF/2. Therefore bs²≤3C. Substituting pP=(p−1)F+1 yields

    λ=bs²(1−1/p)+(s/r)(b/p−c(p−1)).

The leading term belongs to the stated set. The error is at most c(3C)^(3/4)/√r+3C/r. In any bounded interval only finitely many j appear, and the sequence j(1−1/p) can accumulate only at j. The set is therefore closed. For the two explicit intervals take C=5/2. The interval for odd c has distance at least 1/6 from the displayed set, and the interval for even c has distance at least 1/4. With r>1600(c+1)² both error bounds are strictly less than 1/6, as required.

The proof gives exact tests at finite height as well. For positive even excess two the two exceptional square identities and cofactor searches are given in the [large-prime proof](large-neighbor.md). For the ternary family an independently repeated [class-group and exponent census](ternary-repunit-class-order.md) treats all cofactor squarefree parts through five million. A genuine solution would still require an odd integer satisfying the complete divisor-sum and subset-sum conditions.

A second prime-power supplier improves the bound on repeated output primes to r ≪_E N^(5/17), for every positive excess and all input ranks. At every higher fixed output exponent k, an independent argument gives N ≫_k r^(k+2^(−k)) uniformly for r>2E. [Two-supplier proof](output-square-refinement.md) · [Arbitrary output exponent](all-output-powers.md)
