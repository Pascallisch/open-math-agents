# Divisor-sum separation after removing one prime power

Let N be odd and weird, so its proper divisors sum to more than N and no subset of distinct proper divisors sums to N. Write N=Vqᵉ with q prime, q∤V, e≥1. Suppose V is deficient. Put g=gcd(V,σ(V)), b=V/g. Then

    σ(N)/N − 2 > 1/b².

For a **least odd weird N** the hypothesis holds for every prime-power block. A smaller abundant divisor would either be weird or semiperfect, and a multiple of a perfect or semiperfect divisor is semiperfect. Thus every proper divisor of the least example would be deficient. There are no restrictions here on the number or sizes of prime factors, their exponents, or the excess.

In particular, if X is any prime power exactly dividing this least N, then X<2b² for **every** choice of the deleted block in the first statement. Thus all possible N at fixed b divide lcm(1,2,…,2b²−1). This gives a finite effective list even if the number of prime factors and excess are free. The unknown denominator b can grow, so the criterion leaves the original problem open.

## Proof

Write I(V)=a/b in lowest terms and c=2b−a≥1. For e≥1 let S=1+q+⋯+q^(e−1). Define integers D=2b−cq and h=E(N)/g, with E(N)=σ(N)−2N. Multiplicativity gives

    h=D S−c >0,     (q−1)h=D qᵉ−a.

In particular D≥1, q<2b, and

    I(N)−2 = h/(b qᵉ) = D/[b(q−1+a/h)].

The case b=1 would give I(V)=1, V=1 and deficient N. Thus b≥3 is odd. If h=1, E(N)=g is itself a proper divisor of N. Omitting it leaves proper divisors summing to N. If c=D=1 then h=q+q²+⋯+q^(e−1). For positive h the corresponding distinct proper divisors gq,…,gq^(e−1) sum to E(N). Consequently a weird N has h≥2 and lies outside c=D=1.

If D≥2 and q≤b, then q−1+a/h<2b≤Db. If q>b, then c=1 by D>0. The odd integer D=2b−q is now at least 3, and q−1+a/h<3b≤Db. These cases give the desired strict lower bound.

It remains to treat D=1 and odd c≥3. Now q=(2b−1)/c and S=c+h. If h=2, S is odd, so e is odd. It exceeds one because S>1. Hence c≥q²+q−1≥2(q−1). This yields q−1+a/2≤b. If h≥3 and (c−2)(h−2)≥4, then 1/c+1/h≤1/2. Therefore

    q−1+a/h < 2b(1/c+1/h) ≤ b.

The only remaining (c,h) pairs are (3,3), (3,4), (3,5), and (5,3). In them S≤8 and S>1, so e=2 and q=c+h−1. The first gives b=8, the second q=6. In the last two cases bh−q² equals 6 and 5, respectively. This proves I(N)−2≥1/b² throughout. Equality would make E(N)=N/b² a proper divisor of N and therefore also yields semiperfectness.

For the prime-power consequence take X=rᶠ exactly dividing primitive abundant N and put Z=N/X. Direct multiplication gives E(N)=r E(N/r)+σ(Z). Since N/r and Z are deficient, E(N)<2Z. Dividing by N gives I(N)−2<2/X. Combine the inequalities.

## Independent reduction by Team Nonexistence

Suppose bh≤qᵉ. From 2b=dq+D with d=c, we obtain dh<2q^(e−1)≤2S. As DS=d+h this implies D<2/d+2/h. If D is even, then d and h are both even, contradicting D≥2. If D=3, the strict inequality forces d=h=1 and 3 cannot divide d+h. Hence D=1. The cases d=1 and h=1 are semiperfect as above. For h=2, d=S−2, and 2b=qᵉ+S−2q≤qᵉ implies S≤2q. Then e≤2. Exponent one gives d<0 and exponent two gives d=q−1 even. For d,h≥3 the same strict inequality leaves only the four small pairs checked above. Thus no odd weird N has bh≤qᵉ.

## How close can the arithmetic get?

The literature scout gave a family illustrating the coefficient in the inequality. Take any prime q>3 with q=3 modulo 4, b=(q+3)/2, a=2b−1, e=1. The rational expression has c=1, D=3, h=2 and b²(I−2)=1+3/q. The distinct odd divisors of bq cannot sum to 2. This family approaches coefficient one within the rational calculation. The separate requirement that a/b actually equal the index of a deficient V remains essential.

For a concrete construction test take a deficient odd V with g=2V−σ(V) dividing V, so b=V/g. If q=2b−3 is a fresh prime and q>2g, then Vq is weird precisely when 2g is missing from sums of distinct divisors of V. Indeed the excess is exactly 2g, and any divisor containing q is larger. For V=3²·7²·11²·13² we obtain g=819 and q=22019=97·227. The target 1638 is also represented as 21+1617, with both divisors of V. Other deficient-perfect inputs remain eligible for testing.

## Precedents, scope and checks

Dickson proved finiteness for odd primitive abundant numbers with a bounded number of distinct prime factors. Cohen's results constrain their index and prime powers. The scout suggested tracking the denominator of the index of a *cofactor* and combining the resulting gap with primitive abundance. The director derived the one-block estimate and the stronger inequality for weird numbers by explicitly representing the excess in its exceptional cases. The scout checked the proof, including the four residual cases and sharp rational controls. Team Nonexistence supplied the shorter independent parity reduction above. The certificate also exercises the arithmetic on odd deficient cofactors, rational parameters beyond those realized by divisor sums, and the parity exception at b=8. [Dickson](https://doi.org/10.2307/2370405) · [Cohen](https://doi.org/10.1017/S000497270001159X) · [Reproduction](check_gap.py) · [Receipt](gap.txt)

Oddness enters the proof through q and b. For the formal rational input a/b=13/8, q=5, e=2 one has h=3 and h/(bq²)<1/b². This control tests the necessity of the odd-denominator step in the argument. No claim about the weirdness of a number realizing a given rational index is made by this control. Independent referee review is pending.
