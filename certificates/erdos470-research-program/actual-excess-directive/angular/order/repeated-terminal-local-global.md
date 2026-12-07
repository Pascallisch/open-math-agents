# What a congruence detects at a repeated terminal prime

For an odd integer M let b=σ(M) and δ=b−2M≠0. Fix 0<k<b and write E(n)=σ(n)−2n. At a fresh prime q the polynomial to test at height two is

    P(q)=E(Mq²)−k=δq²+bq+b−k.

For every positive m there are arbitrarily large fresh primes with P(q)≡0 modulo m **if and only if** the discriminant b²−4δ(b−k) is a nonnegative square and the two rational roots −v/u, −y/w in lowest terms satisfy gcd(|uv|,|wy|)=1. The [independent proof](../../../first-abundance/actual-excess-ii/terminal-square-local-root-audit.md) treats negative discriminants, repeated roots and primes dividing the content. In particular locality permits the prime to change with the modulus.

For k=2, putting x=2M−δ gives Δ=x²+4δ(2−δ). If M is abundant, δ≠2 and δ²−δ+1<2M, there is a finite modulus blocking even integer q. For δ≥3 the discriminant lies strictly between (x−2)² and x² and has the parity of x² modulo four. For δ=1 it lies between x² and (x+2)². If δ=2, −1 is an actual rational root that is a unit everywhere. For a deficient M, write d=−δ. At any 0<k<b the same argument gives Δ=(2M+d)²−4d(d+k), strictly between the neighboring same-parity squares whenever d(d+k−1)+1<2M. The [earlier all-height theorem](../../../twohundredfiftyfirst/exact-repeated-terminal.md) had already excluded exact equality under that deficient-core inequality. Here the extra conclusion at height two is a modulus rejecting every integer root.

## Two actual cores

* For M=19215=5·3843 and k=2034 one has P(q)=6(43q+41)(q+149). The roots have disjoint bad-prime sets. Thus every modulus admits arbitrarily large prime solutions, and every such physical completion has E(Mq²)>2034. The proper prefix 3843 is deficient, whereas 19215 is abundant. This specifically shows how the [two-singleton detection theorem](positive-two-terminal-congruence.md) fails upon repeating the last prime, even if the original core is deficient and the completed excess is positive. These numbers inherit an abundant proper divisor; their global divisor-sum gcd is divisible by 3.
* For M=15371=19·809 and k=2 one has P(q)=−2(11q+7)(661q−1157), again with disjoint bad-prime sets. Every modulus admits arbitrarily large prime solutions. For all fresh q≥2, I(Mq²)≤(16200/15371)(7/4)<2, where I(n)=σ(n)/n. At the constructed N=Mq² one can also enforce gcd(N,σ(N))=1 by using modulus mM and q>σ(M). Indeed σ(M)σ(q²)≡2 modulo M, a unit. This calculation requires only that σ(q²) be a unit at the old prime bases.
* To the latter example one may add any finite prescribed list of even prime-power heights. At each step choose a fresh prime p>σ(N) congruent to −1 modulo m·rad(N). The power and its geometric divisor sum both reduce to 1 modulo m, and the divisor sum is also 1 modulo every old prime base. The gcd condition persists. Strict deficiency persists because I(p^a)<p/(p−1) and (2N−σ(N))(p−1)≥σ(N). The number can have arbitrarily many prime factors. These examples miss the divisor-subset target 2 as every odd number does, but their actual excess is negative. [Independent check and replay](../../../first-abundance/actual-excess-ii/director-terminal-local-controls.md)

The [earlier positive controls](joint-excess-two-controls.md) already realize excess congruent to 2 on strictly primitive abundant semiperfect numbers. Here the addition is an exact fixed-cofactor classification and elementary factored controls on each side of abundance. These facts do not remove the requirement that the same candidate satisfy the exact integer equality.

## Restoring detection at arbitrary terminal height

Let 0<k<C<D. For ordered primes r≤q take b=C(r+1)<c=Dr, a≥1 and R=b(1+q+…+q^a)−cq^a>0. One finite modulus, chosen before r,q,a, detects R=k for this entire family. Indeed positivity gives r<(D+C)/(D−C) and q<c/(c−b). At each of the finitely many remaining bases the identity

    (q−1)(R−k)=[bq−c(q−1)]q^a−[b+k(q−1)]

bounds the height of a survivor modulo q^(v+1) by v=v_q(b+k(q−1)). Combine these powers, then take a multiple larger than the finitely many remaining |R−k|. The same reasoning works for a fixed number of ordered singleton prefixes followed by the power, provided each proper prefix is relatively deficient. The [independent proof](../../../nonexistence/nonexistence-i-20261207/terminal-power-modulus-audit-terra.md) gives explicit bounds and an example where the extra unit of q-adic precision is necessary. The exponents of earlier prefixes are fixed to one in this argument.

The director derived the classifications, controls and transfer. Terra Nonexistence II independently checked the square cases and padding. Terra Nonexistence I reconstructed the arbitrary-height detection theorem, its ordered-prefix extension and a sharp precision example. No external referee decision is recorded for these results.
