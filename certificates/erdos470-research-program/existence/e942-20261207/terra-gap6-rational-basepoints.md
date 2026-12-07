# Rational-basepoint checks on the coupled gap-six curves

Internal existence-lead analysis, 2026-12-07; no global solubility decision, E942 witness or Dot approval is claimed. The two genus-one quartics and actual inputs are specified in terra-e942-gap6-quartic.md. This note identifies exact failure of several tempting point constructions, and checks local solubility at selected places only.

For A=104sigma(H), B=105H, d=B−A, let h be any positive singleton gap divisible by 6 and

    P=A(r+1)(r+h+1),  T=B r(r+h)−P,
    Δ=P²+4T(P−157).

The simple construction T(r)=0 fails over Q for every such gap and every H with 3∤H sigma(H). The discriminant of T is d²h²+4AB. Since v3(B)=1, 3∤A and 3|h, that discriminant has v3 exactly one and cannot be a rational square.

For both physical seeds v2(A)=27. A putative point t=0 would force P=157. With h=2k this requires A(Ak²+157) to be an integer square. Its 2-adic valuation is odd, since Ak²+157 is odd; hence t=0 gives no rational r for any even gap. Also P=0 gives r=−1 or −h−1: at the first Δ=4·157·B(h−1), with odd 3-adic valuation, and at the second Δ=−4·157·B(h+1)<0. Neither gives a rational point for h a positive multiple of 6.

For h=6 specifically, t=−1 gives a quadratic in r whose discriminant is 3 mod 5 for both seeds; t=1 gives a quadratic whose discriminant has v3=1 for both. Thus the obvious t=−1,0,1 and leading-coefficient-zero constructions fail, but this is not a general rational-point exclusion.

The required actual residue conditions sharpen the search. Both H are 1 mod 8 and have (H/13)=−1. From Q=H t²r(r+6) and Q=3 mod 8, one gets r=3 or 7 mod 8. Together with the earlier mod-105 filter, r mod 840 lies in {31,271,451,691}. From Q=−1 mod 13, r(r+6) must be a quadratic nonresidue, giving r mod 13 in {1,6,8,9,11,12}, and t²=−1/[H r(r+6)] mod 13.

These checks do not create a local contradiction. The replay verifies nonsingular unit points modulo 3,5,7,13 on each curve, so ordinary Hensel lifting gives points over each corresponding Q_p. At 2, A is divisible by 2²⁷; for each r=3 mod 4 the exact equation modulo 2²⁷ becomes t²=−157/[B r(r+6)], a unit congruent to 1 mod 8, hence has four roots modulo 2²⁷. Its derivative in t has 2-adic valuation one, so generalized Hensel lifting produces a 2-adic solution. No claim is made at other places or about global rational points.
