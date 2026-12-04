# A cubic prime factor and fourteen elliptic curves

For an odd N = p³m² with p prime and p coprime to m, put S = p³+p²+p+1. At excess E = σ(N)−2N > 0 the exact multiplier

    B = (2m²+Ep)/S = p σ(m²)−2(p−1)m²

is a positive odd integer. The identity follows by multiplying the divisor-sum equation by p and using p⁴ = (p−1)S+1.

At E=2, if p³ ≥ m² then 0 < B < 2, so B=1. The resulting equation is 2(m²−1)=(p−1)(p+1)². With x=(p+1)/2 and y=(m−1)/2 it gives y²+y=x³−x². This is the established X₁(11) curve of rank zero and torsion order five. Its four affine rational points have x equal to 0 or 1. As x≥2, the cubic block is impossible. In fact B is always at least 3 at E=2 in this family, giving 2m² ≥ 3S−2p. [Curve data](https://www.lmfdb.org/EllipticCurve/Q/11/a/3)

The director extended the reduction. Suppose E=2r t² and B=t² for positive integers r,t. Then 2(m/t)² = S−2rp. Thus X=2p and Y=4m/t give a rational point on

    Y² = X³ + 2X² + 4(1−2r)X + 8.

For r=1 the same X₁(11) change of variables works with m/t in place of m. For each r in the list below the displayed curve has trivial rational group, so this multiplier is impossible. Both cofactor rank and t are unrestricted.

    41, 57, 65, 113, 265, 281, 297, 321, 345, 353, 377, 409, 465.

The fourteen cases including r=1 are precisely the rank-zero returns in the recorded algebraic scan through r≤513 with r ≡ 1 modulo 8. No inference about individual integral points on the higher-rank curves is needed. A direct congruence also gives σ(N)−2N ≡ 2 modulo 8 for every odd N=p³m², independently of the sizes of the two factors. Indeed σ(m²) is odd, S is 4 modulo 8 if p ≡ 1 modulo 4 and is 0 otherwise.

## Algebraic and analytic checks

`gp -qf curves.gp` uses algebraic 2-descent rank bounds and enumerates torsion. To run the independent central-value argument, use `python -BI central_value.py` with gp on PATH, or pass its executable as the last argument. Both were replayed with PARI/GP 2.17.2. The analytic verification uses GP to compute exact modular-form coefficients. Python separately checks point counts at small good primes and bounds rational torsion using good reduction away from each candidate torsion prime. [Exact lower bounds](central-values.txt) · [PARI algebraic rank bounds](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank)

The minimal integral model used in that check has coefficients [0,−1,1,−v,v/2], with v=(r−1)/2. From the displayed curve take x=(X+2)/4 and y=(Y−4)/8. The computed discriminants have good reduction at 2 and 3 and valuation below twelve at every bad prime. Multiplicative reduction has conductor exponent one and local sign −(−c₆/p). The only additive prime in this list is 13, with conductor exponent two. At a tame additive prime congruent to 1 modulo 12 each applicable local root-number formula gives +1. The check obtains global sign +1 for all fourteen models.

For conductor C and sign +1, modularity and the functional equation give L(1)=2Σ aₙ qⁿ/n with q=exp(−2π/√C). The Hasse bound and Euler factors give |aₙ|≤d(n)√n≤2n, including at bad primes. Thus the absolute tail of the sum before the factor of 2 is at most 2q^(M+1)/(1−q). The checker uses the alternating Machin series for π, rational Taylor bounds for exp, and directed integer rounding at every power and partial sum. All fourteen certified central lower bounds are positive. The rank-zero case of the Gross–Zagier–Kolyvagin theorem then gives algebraic rank zero independently of the descent computation.

Team Nonexistence found the dominant-cube exclusion. The director independently obtained the same change of variables, found the thirteen further curves, and verified the determinations by descent and by central-value bounds. Each conclusion applies to the stated exponent, multiplier and excess.
