# Two surviving excesses for extensions of a fixed odd deficient core

Director, 7 December 2026. Let σ denote the sum of positive divisors, s(P)=σ(P)−P, and E(N)=σ(N)−2N. An abundant N is semiperfect exactly when a subset of its distinct proper divisors sums to E(N), by complementation. Every multiple of a semiperfect integer is semiperfect, by scaling its representation.

Remove the final prime from the [physical mixed-height control](physical-sparse-output-control.md). Write the remaining integer H=Vx with

    V=3²·5·7·317⁴·967·991·997·1033·1051·1087·1951·68311·173592403,
    x=88494327859513,   H_b=Vx^b (b≥1),   H=H_1,   g=954.

The family here consists of multiples of this particular H. Arbitrary exponents and an arbitrary number of exterior primes are allowed unless a statement specifies a count.

## A reusable terminal-prime criterion

Let P be odd deficient, d=2P−σ(P)≥2, P≥64g², and suppose its proper divisor subset sums contain [g,s(P)−g]. Set T=2P/d. Eventual abundance of Pq^a for a fresh prime q requires q<T by saturation. If q≤floor(T)−1 and the fractional part of T exceeds g/d, then E(Pq)=d(T−1−q)>g. The [terminal-prime theorem](../../../nonexistence/terminal-prime-power.md) makes Pq semiperfect. If floor(T) is composite, every exterior prime of any weird multiple of P must consequently exceed T. This argument controls each prime even when other primes occur in the multiple.

If r<s are the only exterior primes, with any positive exponents, abundance after saturating both prime factors forces

    r<2T,      s<T(r−1)/(r−T)=T[1+(T−1)/(r−T)].

For the first bound use (1−1/r)²≥1−2/r. For the second use (1−1/r)(1−1/s)<1−1/T. A uniform separation of T from the next integer therefore bounds both bases independently of both heights.

## The prefix at every height

The first 20 proper divisors of V total 8018 and cover [954,7064] by subset sums. Each remaining ordered proper divisor c satisfies c≤(previous total)−1907. Thus V has a full proper center. The proper-layer fold from V through x^b is valid because xg≤s(V)−1907 and (x+1)s(V)≥V+1907. For every p^a exactly dividing V, E(Hp)=σ(H/p^a)−p(2H−σ(H)) lies in [954,s(H)−954]. It is represented, hence in any weird multiple of H the thirteen exponents in V must retain their displayed values. The [Nonexistence I proof and replay](../../../nonexistence/nonexistence-i-20261207/sparse-control-terminal-audit-terra.md) check the initial enumeration and all thirteen inequalities independently.

Set D=2V(x−1)−σ(V)x>0. Direct expansion gives

    d_b=2H_b−σ(H_b)=[D x^b+σ(V)]/(x−1),
    T_b=2V(x−1)x^b/[D x^b+σ(V)].

Both increase with b. Exact rational endpoints give d_1>1908, floor(T_1)=100088415977033525 (divisible by 25) and floor(T_2)=floor(T_∞)=100088415978312720 (even). All fractional parts lie strictly between 1/2 and 3/5. Here U=100088415978312721 bounds every T_b. The terminal criterion applies. Every new prime of a weird multiple exceeds T_b, hence exceeds 100088415977033525. A single such prime cannot produce abundance even at saturation. There must be at least two.

## From one certificate to arbitrary rank

All possible weird multiples have the same divisors below 954, namely

    1,3,5,7,9,15,21,35,45,63,105,315,317,951.

Their subset sums miss precisely 312,630,942,948 among the positive multiples of 6 below 954. Since the fixed 5 and 7 give 6 and 8 as divisor-sum factors, the actual excess is a multiple of 6 congruent to 2 modulo 4. Only 630 and 942 survive. Under the displayed old heights and with all exterior primes above 953, either exact equality would itself certify weirdness. Existence of either is open.

The H_b center remains available in any multiple. Consequently a weird multiple has either E=630, E=942, or E>s(H_b)−954≥7342932460058674352335930491277829180823901285096775575542813. The last lower bound is on the actual excess in the third alternative of this family.

The displayed fourteen coins sum to 1892. Their maximum adjacent subset-sum gap is at most 10: upon adjoining an ordered coin c to sums with total A and gap at most 10, the union with its translate has gap at most max(10,c−A); the only extremal step is 951−941=10. Thus, in any multiple P of H with a full proper center of radius g, lower-fringe sums, their reflections in s(P), and the center give maximum proper-sum gap at most 10. Set

    B=floor((s(H)−1907)/10)=734293246005867435233593049127782918082390128509677557554186.

For any fresh odd q≤B, we have 10q≤s(P)−1907 and P+1907≤(q+1)s(P). The latter follows from 4s(H)≥H+1907 and monotonicity of σ(P)/P. Fold the rows q^j times the proper divisors of P, then insert Pq^i for i below the final exponent. Adjacent translates overlap or touch by these two inequalities. The proof and its historical provenance are in [the sparse-tail fold](../../../nonexistence/sparse-tail-first-abundance.md). Starting with H_b this keeps the same center at arbitrary rank and heights. If every exterior prime is at most B, the true excess of a weird multiple must be 630 or 942.

With exactly two exterior bases r<s, the terminal-prime criterion gives r<2U and s<3U²<B, since r−T_b>2/5. Thus the preceding conclusion applies without any prescribed bound on the primes.

With exactly three exterior bases r<s<t, saturation gives r<3T_b and s<2T_b(r−1)/(r−T_b)<6U²<B by the same Bernoulli estimate on the two remaining factors. Thus both initial new prime-power blocks fold. Choose a weird multiple of H minimal under divisibility among the divisors of the given number. If it retains all three bases, every proper divisor of it that contains H is deficient: a semiperfect or perfect divisor scales, and a weird divisor contradicts minimality. Its last prime block therefore first crosses over a deficient P with a full proper center, P≥64g² and even deficiency at least 2. The terminal-prime theorem covers all E≥954. If the minimal divisor has two exterior bases, the preceding two-base argument applies. Thus every weird multiple of H with at most three exterior bases has a weird divisor containing H whose own excess is 630 or 942. A larger multiple may have a different actual excess. Terra Nonexistence II independently checked the [two-base proof](../../../first-abundance/actual-excess-ii/sparse-prefix-two-tail-audit.md) and [three-base extension](../../../first-abundance/actual-excess-ii/sparse-prefix-three-tail-audit.md).

## An exact cofactor obstruction rules out two new primes to the first power

For a candidate N=Vx^b L with gcd(L,Vx)=1 and a specified actual E, the full divisor-sum congruence gives

    2H_b L ≡ −E mod σ(H_b).

Separately, since G_b=σ(x^b) divides both σ(N) and x^(b+1)−1, multiplication of the first congruence by x gives G_b | 2VL+xE. The right side is positive. These two congruences together bound the whole exterior cofactor L uniformly in b without factoring σ(H_b).

At b=1 the least nonnegative solution of the full congruence is C_E, where

    C_630=1301721088135499248168894707573075963022345323158603359554877,
    C_942=2249424617436771153719537989596098186945696309716766135217665.

Suppose L<C_E. For b≥8, G_b≥G_8>2VC_E+xE, impossible. For each b=1,…,7 put h=gcd(2H_b,σ(H_b)). If h does not divide E the congruence is impossible. Otherwise compute its least nonnegative residue modulo σ(H_b)/h by inverting 2H_b/h. In every case that residue is at least C_E. The [short exact replay](check-physical-cofactor-floor.py) gives all fourteen entries. Thus L≥C_E at arbitrary old height and exterior rank, whenever its true excess has the indicated value.

For two new primes to the first power, L=rs<6U³<C_630<C_942. This excludes every odd weird multiple of H with exactly two new prime factors both to exponent one. For two exterior bases any witness must repeat at least one and realize one of the two actual excesses. This restriction applies to a single specified H. The cofactor floor applies to the stated equalities independently of the number of prime bases in L. The replay does not establish that either minimum residue can occur physically.

The director derived the fixed-prefix and cofactor conclusions from the earlier control, proper-center theorem, and saturation. The two Nonexistence leads' signed internal checks are linked above. This is incremental research; the original Erdős problem and this core's repeated-exponent cases remain open.

[Terra Existence's separate reconstruction](../../../existence/e942-20261207/terra-sparse-excess-terminal-review.md) verifies both cofactor floors and independently excludes the singleton pair. On the exact positive targets, the first singleton prefix is deficient, and the exact singleton formula even gives rs<4U³.
