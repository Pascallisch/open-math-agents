# Checking all exponent vectors from the squarefree support

**Scope.** This is a sufficient test for semiperfection when the primes outside a chosen deficient core are fixed. The same test covers independently varying positive powers at every one of those primes. It permits holes in the core's divisor sums. No claim is made that every prime support passes the test. The director derived the height extension. Nonexistence II independently audited it, proved the sharper exact list of checks on the squarefree support, and supplied a second physical example. The director and Nonexistence II both derived and checked the gapped-digit extension. The underlying disjoint-row and interval arguments build on the literature scout's three-prime work and earlier project terminal lattice and height propagation results.

Let K be a positive deficient core, h a positive common divisor of K and σ(K), S=σ(K)/h and d=(2K−σ(K))/h. Let C consist of all integers j such that hj is a subset sum of the full divisors of K. It contains 0 and S. Write g for the largest consecutive difference in sorted C. Let Q be a squarefree product of distinct primes coprime to K. Write T for any integer with radical Q. Each proper divisor v of T indexes a disjoint row of proper divisors of KT, namely all vx with x|K. The sums from these rows in units of h include the digit sums with weights v and alphabet C. Define M(T)=S(σ(T)−T). The actual excess in these units is e=M(T)−dT.

**Finite certificate.** Suppose the squarefree lower rows physically cover every multiple of h with coefficient in [F,M(Q)−F], where F≥1 is an integer, 2F≤M(Q), and F≤dQ. Write Γ=(M(Q)−2F+1)/Q. For each p|Q sort the list of rational numbers

$$
1,\qquad p/v\quad(1<v,\ v\mid Q/p).
$$

in increasing order. For every entry λ, require

$$
g\lambda\leq\Gamma+S\sum_{\nu\text{ earlier}}\nu.
$$

Then for all T with radical Q the physical lower rows similarly cover [F,M(T)−F]. Any weird KT therefore has 0<e<F, and e must be a missing squarefree lower-row coefficient. In fact gcd(S,(2K/h)Q) divides e. If no positive initial hole below F meets this congruence, every abundant KT is semiperfect.

**Proof.** On increasing the current exponent of p by one, write T=p^a U. The newly available proper lower-row weights, divided by T, are exactly 1 and p/v for 1<v|U. The 1 is the old top, now proper. The radical list is present. Every additional weight is at most its maximum, since the smallest prime of U equals that of Q/p when U>1. Intervals translated by the scaled coefficients of a fresh row of weight b form a single interval whenever its available width plus one is at least gb. The new width increases by Sb. The normalized width plus one is

$$
\frac{M(T)-2F+1}{T}=S\left(\frac{\sigma(T)}T-1\right)-\frac{2F-1}{T}.
$$

It is nondecreasing with each exterior exponent. Thus, at any T, the radical list fits in order. Its final capacity also fits every remaining row. Induction yields the claimed interval for all exponents with no cap. When e≥F, e≤M(T)−F follows from dT≥F. A representation of e here represents the physical excess among proper divisors, and complementing represents KT. Below F the old squarefree lower-row coins persist. The congruence follows from e=Sσ(T)−(2K/h)T and Q|T. Nonexistence II also proved that this is the exact gcd over all signed excess coefficients. Apply the difference f(a+1)−p f(a) successively in each exponent. Each destroys the pure-product term and sends σ(p^a) to 1 on its coordinate, so the common divisor divides S. At T=Q it then divides (2K/h)Q.

**Two physical examples.** With K=15, h=1, S=24 the true core digit alphabet skips 2 and has maximum gap 6. At Q=11·13·17 the finite checks pass with F=11. Every positive excess below 11 must equal 6, and 6=1+5. Therefore every abundant 15·11^a·13^b·17^c is semiperfect for arbitrary positive a,b,c. The squarefree input is deficient, and raising 11 or 13 by one gives a strictly primitive abundant input. Nonexistence II independently found Q=7·19·29 with F=18. Its only nonnegative missing coefficients below F are 2,14,17, none divisible by 6, giving the same conclusion for this second support. Raising 7 once yields a strictly primitive abundant integer 404985. These examples illustrate the finite test. Direct divisor scaling may yield alternate proofs on particular menus.

**An infinite range of prime supports.** In the complete case g=1 and d=1, let r≥3 be fixed and let the exterior bases p₁<⋯<pᵣ all be asymptotic to rS as S grows. Write w=pᵣ−p₁. If

$$
\liminf_{S\to\infty} \frac{w^2}S>\frac{2r(r-1)}{\min(2,r-2)},
$$

a weird completion at any exterior heights must have

$$
S<e<F=p_1\left\lceil\frac{p_1-S-1}{w}\right\rceil=(r(r-1)+o(1))\frac{S^2}{w},\qquad \gcd(e,T)=1.
$$

Indeed the unit, minimum and maximum rows at fixed count t of exterior coins cover every integer between the extrema plus the S unit coins, since w≤S+1. Successive count intervals from ceil((p₁−S−1)/w) to its reflection touch. Adding all other singleton rows gives the central interval with F as above and width C₁−2F, C₁=S(1+Σpᵢ), since the starting width exceeds every singleton weight eventually. For positive actual excess, 1/(S+1)<Σ1/pᵢ even at arbitrary heights by the saturated Euler factors. Writing μ=Σpᵢ/r yields μ≤rS+Oᵣ(1+w²/S) by the exact expansion Σ1/pᵢ=r/μ+Σ(pᵢ−μ)²/(μ²pᵢ). Also 2μ−p₁−p₂≥min(2,r−2)w/r by summing lower bounds for the ordered primes. Consequently C₁−p₁p₂≥(min(2,r−2)−o(1))Sw; this exceeds 2F eventually. All degree-two radical rows now fit, since after the first is added its contribution to width dominates any other degree-two weight. After degree j with 2≤j≤r−2, the contribution S binom(r,j)(rS)^j(1+o(1)) exceeds a weight of degree j+1 since binom(r,j)>r. This proves the squarefree center. For an exponent increase at pᵢ first adjoin the new weight Tpᵢ/(pⱼpₖ) with j,k distinct from i. Old normalized width is at least 1−o(1), uniformly in exponents; the normalized increase is 1/r+o(1), so every other new weight, at most (1+o(1))T, fits. This proves all-height coverage. Finally all e≤S are covered by the unit row, and any p|T dividing e would give e/p≤S eventually, representing e on the p row alone. This proves the coprimality. More precisely a miss requires e mod p₁>S+w floor(e/p₁): at fixed count floor(e/p₁) the two extreme rows and the unit row cover every offset up to that endpoint.

The bounds are uniform in the exponents for fixed r, with onset depending on the support sequence and the margin in the strict width inequality. They give no unrestricted upper bound on the number of bases. For a general deficient core the finite seed interval and radical inequalities are substantive hypotheses. Failure of the test leaves the support open.
