# The 105-prime minimum cannot jump beyond the old proper sum

Director. The previous minimum-tail analysis used that distinct odd primes differ by at least two. This strengthens it by keeping the residue classes already forbidden by the seed and the low-prime wheel. The base theorem below does not assume a certified divisor center or an admissible order.

Let C be any odd multiple of H=906465 with D=2C−σ(C)≥210. Suppose q₁<⋯<q₁₀₅ are distinct fresh primes, and consider arbitrary positive exponents. If q₁≥C−336, then the extension is deficient, even at saturated exponents. In particular when D=210, exactly 105 remaining primes **cannot** give a genuinely beyond-proper-sum abundance crossing, since the old sum is C−210. This eliminates the conditional ten-offset beyond-s branch of the preceding work at its minimum tail size, rather than merely repairing the first excess band.

## General result with no fixed seed or center

Let m≥35, let C be odd with C≥16m² and D(C)≥2m, and suppose m distinct new prime bases all exceed C−2m. Then **no powers of these bases complete C to abundance**. In particular if D(C)=2m, a genuine jump beyond the old proper-divisor sum cannot be followed by an abundant completion with just m such bases. This requires no special factorization of C.

Every prospective prime is larger than five, so within each block of 30 consecutive integer offsets there are at most eight possible values (the eight classes coprime to 30 after translating by C). Oddness places the least possible offset at −2m+2. Thus if t_i is the i-th actual offset, for 1≤i≤m,

    t_i ≥ T_i = −2m+2+30 floor((i−1)/8).

All T_i satisfy |T_i−1+v|≤2m for 0≤v≤1. Compare each saturation factor with C+T_i, and use the same integral identity as below. Since D≥2m, the required log increase is greater than m/C+m²/(2C²). The coefficient margin before the remainder is

    m(m−1)/2 + ∑ T_i
    = [3m(m−36)+15 r(8−r)]/8,    r=m mod 8.

This follows from 16∑_{i=0}^{m−1} floor(i/8)=m²−8m+r(8−r). For m≥37 the margin is ≥3m/8; for m=35,36 it is respectively 15 and 30, also ≥3m/8. Meanwhile the log remainder coefficient is bounded by 4m³/(C−2m)<3m/8 when C≥16m². Thus the saturated product remains below 2. This is an elementary residue-packing argument, with no asymptotic prime distribution input.

The proof does not exclude a branch with q below C−2m, nor a genuine beyond-old-sum jump when D>2m but q≤C−2m. The stated corollary for beyond-old-sum requires D=2m.

## Exact residue bound and analytic remainder

Put W=11·13·17·19=46189 and b=C mod W. Each actual offset q_i−C is even and, since q_i is larger than every prime of H and of W, obeys gcd(q_i−C,H)=1 and gcd(b+q_i−C,W)=1. For any even A≥0, let t₁<⋯<t₁₀₅ be the first 105 even integers at least −A obeying those two residue conditions. If q₁≥C−A then each actual offset is at least the corresponding t_i, regardless of any further primality restrictions. Enumerate all W choices for b exactly. The useful rows are

| A | Minimum ∑t_i over all b | Bound B for absolute value of t_i−1+v |
|---:|---:|---:|
| 208 | 8326 | 466 |
| 336 | −5180 | 335 |

The standalone integer scan [wheel.cpp](wheel.cpp) computes minima and max bounds, stopping only after 105 admissible offsets in each residue case. It allows all candidate odds passing the wheel; it never assumes the surviving values are prime. [Replay output](wheel.out).

The saturation factor q_i/(q_i−1) decreases with its argument, hence the sum of logarithms of the 105 saturation factors is at most

    ∑ ∫₀¹ [C+t_i−1+v]^(-1) dv
    ≤ 105/C + (105/2−∑t_i)/C² + 105 B² / [C²(C−B)].

The inequality follows from the exact expansion 1/(C+y)=1/C−y/C²+y²/[C²(C+y)]. An abundant completion would require that log-sum to exceed

    −log(σ(C)/(2C)) ≥ −log(1−105/C) > 105/C+(105²/2)/C².

For A=336 the coefficient separation before the remainder is 5460−5180=280. Since C≥H, the remainder's coefficient is at most 105·335²/(H−335)<14. This proves the theorem, independently of floating-point or logarithm evaluations.

In the genuinely beyond-s branch with D=210, r is odd and C is odd, so q₁>C−210 implies q₁≥C−208. Using A=208 leaves a gap of more than 13760/C² below the required saturation log after the **first 105** bases. Thus for any abundant completion in this branch with m remaining bases,

    m≥106,     ∑_{i≥106} 1/(q_i−1)>13760/C²,
                q₁₀₆−1 < (m−105)C²/13760.

For m=106 this is a quadratic bound on its largest prime, whether repeated or singleton. Both inequalities follow by bounding log(q/(q−1))<1/(q−1) on the remaining bases. The exact positive margin at C=H is 5460+8326−105·466²/(H−466)>13760.

## Consequence for small-anchor first escapes

In the previous certified moving-order setting a first escape with exactly 105 remaining bases has D=210. Its first prime r must now satisfy r≤C−338 by parity. If the current center parameter can be taken F≤129, then this cannot be a first escape at all. The old lower holes are a subset of the original eight H-holes, since all integers 92 through 128 are represented by old proper divisors; hence the full 3-lattice holds at this prefix. If r≤S−2F+1 the old whole-cap fold goes through. Otherwise r>S−2F+1 and r≤C−338 put it in the analytic repair band: r≤min(S,C−2F) and 3r≥σ(C)+2F because C≥906465. Its δ=S−r≥128 is at least every old lower hole, giving the exact modulo-three protection criterion at all heights. So the repair also goes through, a contradiction.

Thus in this class either the moving anchor at a 105-base escape is genuinely larger than 129, or more than 105 bases remain. No restriction at all is needed on the anchor to eliminate the genuine beyond-s 105-base branch. This does not solve arbitrary near-cap escapes with enlarged anchors or odd weird existence.
