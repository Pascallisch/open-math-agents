# A six-order height gain from the unique odd exponent

Work in the five-fresh-base core of the rank-thirteen four-tail method. Write

    H=105·13^β·p^a·∏_(i=1)^4 q_i^(2e_i),

where β≥2 is even, a≥1 odd, e_i≥1, the five fresh odd prime bases are distinct and coprime to 105·13, and σ(H)=2H−6. In this entire shape, without a first-fresh-prime or total-height cutoff, **H>2.53·10^28**. If a≥3 then H>2.45·10^35. This is not the mixed-odd case or a bound on general odd weird numbers.

## The mixed congruences force a large marked base at β=2

If β=2, T=17745, S=35136 and D=2T−S=354 for the fixed seed. Every singleton fresh subprefix is deficient, so p>S/D and therefore p≥101. The exact equation yields p≡3 mod8; the 13² output contributes another factor of three beyond that in σ(105), forcing p≡2 mod3. The cross-block result gives (p/61)=−1. Independently, the odd-divisor h=1 reciprocity requires (p+1/5)(p+1/7)=+1. Finally 13∤p+1, since p+1 divides σ(p^a), whereas 13 divides H but cannot divide σ(H). These conditions jointly leave no prime below 947. Under the extra condition a≡3 mod4, the further even-half-index residue filter gives p≥2531. These exact least-prime calculations scan only the bounded interval up to each displayed endpoint. They do not assert that the endpoints are attainable.

In particular the first fresh prime cannot be the odd block when β=2 and the five-base first-prime bound x≤523 is used. The least marked prime exceeds that bound, irrespective of the height of a or of the even blocks.

## Weighted estimates, including all β≥4

For any β let T=105·13^β, S=208·13^β−16, D=2T−S. Deficiency gives `Σ1/q_i < (Dp−S)/(S(p+1))` after keeping the singleton contribution of p. Thus

    H > T p^a [4S(p+1)/(Dp−S)]^8.                         (1)

For β=2, the right side increases in p for p≥947 and a≥1. For a=1 the derivative has positive sign precisely when `(1+1/p)(Dp−S)>8(S+D)`; the left side increases and the exact difference at p=947 is positive. Larger a only helps. At p=947 and a=1 the floor of (1) is 25365302239731971562367540362. If a≥3, either a≡3 mod4, with p≥2531 and a≥3, or a≡1 mod4, with p≥947 and a≥5. Evaluating (1) gives respectively 2.4535·10^35 and 2.0400·10^40 as rounded-down inequalities.

For a complementary bound requiring no marked-prime condition, use `1/p+Σ1/q_i<D/S`. Weighted AM–GM on a copies of 1/(ap) and two copies of each 1/(2q_i) gives

    H > T [ (a+8)S/D ]^(a+8)/(a^a·2^8).               (2)

Here a can also be replaced by any smaller positive multiplicity for a lower bound. At β≥4 use the minimal seed β=4, since T and S/D increase with β. Even just a=1 or a=3 gives respectively more than 6.44·10^30 or 1.899·10^36. This verifies the stated uniform height lower bounds, including β not congruent to two modulo six.

Some useful consequences for a next targeted search: below H=10^32 only β=2 or 4 and a=1 can remain. If one even outsider occurs at exponent ≥4, the weighted AM–GM puts weights (1,4,2,2,2), at least 2.84·10^33 over the minimal seed. Thus below 10^32 every even outsider must be squared exactly. In those two remaining profiles the four even bases can be fixed first, regardless of where p is ordered, and the final marked prime solved by the linear deficiency equation. No such higher-height traversal is claimed here. The inherited four-base exterior inequality, where valid, converts the uniform bound to N>2.04·10^142.

[Exact arithmetic and prime-filter replay](check-single-odd-height.py). The cross-block proof came from synthesizing Thing 2's unique-odd setting with exact output reciprocity and was independently checked by Team Nonexistence.
