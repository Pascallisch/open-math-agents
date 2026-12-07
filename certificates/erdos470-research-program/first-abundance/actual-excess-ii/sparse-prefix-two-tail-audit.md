# Sparse H: proper-center fold and two exterior bases

7 December 2026. The sparse control and block data are from `actual-excess-directive/angular/order/check-e942-sparse-control.py`. Nonexistence I independently established the proper centers, original-height restriction and bounds on T_b in `nonexistence/nonexistence-i-20261207/sparse-control-terminal-audit-terra.md`; the director proposed the present bounded-prime and two-exterior-base transfer. This note checks the transfer and exact small constants, conditional on that prior audited input.

Let H be 315 times all listed Q blocks except 43202142560108113, x=88494327859513 and H_b=(H/x)x^b, b≥1. Write s(P)=σ(P)−P and g=954. The prior audit gives the proper subset center [g,s(H_b)−g], deficiency d_b>0, and T_b=2H_b/d_b<100088415978312721=:U, with fractional part in (1/2,3/5). It also proves that any odd weird multiple of H has all other original block heights fixed and all exterior primes greater than T_b.

The exact baseline bound is

    B=floor((s(H)−1907)/954)
     =7696994192933620914398249990857263292268240340772301441867.

If q is a fresh odd prime with q≤B and P is an intermediate multiple of H_b with a proper subset center [g,s(P)−g], then

    qg≤s(P)−2g+1,      P+2g−1≤(q+1)s(P).                 (1)

The first follows from s(P)≥s(H). For the second, q≥3 and exact arithmetic gives 4s(H)≥H+1907; since I(P)≥I(H) and P≥H, the same inequality holds with P. These inequalities propagate the proper center to Pq^a for every a≥1.

For the propagation, the proper-divisor subset-sum set of P has maximum gap at most g, because it contains [g,s(P)−g] and both endpoints 0,s(P). Add the independent rows q^i times proper-P divisors for i=0,…,a. At each new row, its scaled maximum gap is at most q^i g and the current interval width covers that gap by the first inequality in (1). This yields [g,s(P)(1+⋯+q^a)−g]. Then append the distinct proper divisors Pq^i, 0≤i<a. The second inequality in (1) ensures each insertion preserves the center. The final total is s(Pq^a). Repeat over all exterior blocks, with arbitrary exponents and rank.

If N is abundant and E≥g, this proper center represents E because E=s(N)−N≤s(N)−g, as N≫g. A weird N in this bounded-exterior-prime class must therefore have 0<E<954.

The old-height and exterior-prime restrictions ensure the divisors below 954 are exactly

    1,3,5,7,9,15,21,35,45,63,105,315,317,951.

An exact small bitset gives missing positive multiples of 6 below 954: 312,630,942,948. Here 6|E because 3|N and the fixed 5-block gives 6|σ(N); also 4|σ(N) because the fixed 5- and 7-blocks supply even divisor sums, so E≡2 mod4. Hence the only possibilities for a weird N are E=630 or 942.

For the converse, these two excesses are themselves sufficient for weirdness whenever the old-height pattern holds and every exterior prime is >953: the actual positive divisors eligible to sum to either E are then precisely the displayed low H-divisors, which miss both targets. The excess condition alone does not license that conclusion if extra primes ≤953 are allowed.

## Exactly two exterior bases

Let the exterior primes be r<s, both with arbitrary positive exponents. Any weird multiple has r>T_b. Saturating the r-block gives

    I(H_b r^a)<2[1−(r−T_b)/(T_b(r−1))].

If N is abundant, saturation of the s-block forces

    s<T_b(r−1)/(r−T_b).

Since frac(T_b)<3/5, integer r>T_b gives r−T_b>2/5. Also T_b<U and T_b>2, yielding s<3U². The exact check is

    3U² = 30053073039143295586650630211271523 < B.

Thus both r,s are below B, irrespective of their heights, and the preceding fold forces the actual excess of any such odd weird multiple to be 630 or 942. This is only a necessary result for the fixed H; neither excess is constructed.

`sparse-prefix-two-tail-audit.py` independently checks H's low-divisor menu, the four missing multiples of 6, the rational endpoint windows T₁,T₂,T_∞, the baseline fold inequality and B>3U². It does not redo the 61439-divisor proper-center proof or the old-height exclusion, which remain attributed to Nonexistence I's frozen audit.
