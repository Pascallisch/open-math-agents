# Exact first missing excess-lattice values across the seed boundary

Director, building on Duet's near-cap measurements and the independently checked affine lower-hole recurrence. Team Nonexistence separately checked denomination stability, the true-excess congruence, and exactly replayed q=786983 through the height-two transition. Let H=906465, s=786975, M=σ(H)=1693440, and W=s−183=786792. For a fresh prime q and k≥1, let S_k=σ(Hq^k)−Hq^k be the total proper-divisor sum. We determine the first missing positive multiple of 210 in [0,S_k] for every q>W and all heights. These are subset-sum statements about deficient seeds, not weird witnesses.

## Inside the repaired band, W<q≤s

Eleven primes preserve every 105-multiple (hence every 210-multiple) by the previous exact residue theorem. Four primes do not. For those four:

| q | S at height 1 | First missing 210-multiple at height 1 | First missing 210-multiple at every height ≥2 |
|---:|---:|---:|---:|
| 786887 | 619262090265 | None in range | 8762768243460 |
| 786941 | 619304586915 | None in range | 619345507830 |
| 786959 | 619318752465 | None in range | 1332670209780 |
| 786971 | 619328196165 | 619261184220 | 619261184220 |

Two exact methods support these values. In the first, take constant-source elements A at height 1 and Z_0 at height 0 and use the affine lower-hole recurrence. On residues modulo 210 an edge r→qr+t mod210 carries integer cost x→qx+t. This map is strictly increasing for x≥2, so the smallest attained representative of a residue dominates larger representatives for every continuation. The resulting label-setting queue gives exactly the smallest low 210-multiple in any positive height. For the first height include both the direct low holes and their reflections; S_1≡105 mod210, so reflection changes the target residue on low holes to 105. This queue produces the listed high-height values and explicit paths at height two. See [orbit replay](excess-floor-draft.py), which is exact despite its historical filename.

The second method does not use the affine hole recurrence. Construct the exact proper and full subset-sum intervals P and Y of H from its divisors. To test x=qv+c, select a lower-layer sum c+qj∈Y, giving quotient v−j in the prior proper sumset. Break the digit interval [0,q−1] where one of these Y options changes or the maximum allowed quotient changes. Within each piece it suffices to test the least digit in each class modulo 210, then find the least eligible quotient in the gaps of the union of intervals. At height two only a small initial part of P(Hq) is needed and that part is computed directly from Y+qP, clipping at the maximum quotient. This independently verifies every smaller target and the first failure at heights 1 and 2. It is an exact exhaustive residue/interval check, not a numerical sample.

At heights k≥3, the divisors that can newly occur after height two are at least min(Hq²,q³). All four listed height-two first gaps are below that bound and below S_2. Thus the first gap remains exactly the same forever, by denomination stability. The first-height '<none>' means the entire range through S_1, not the absence of numbers outside the proper sum range.

## Beyond the previous proper-divisor sum, q>s

The smallest positive multiple of 210 above s is 787080. If q>787080, it is missing at every height: it is below both H and q, so only old proper divisors of H may occur, whose total is s. All preceding 210-multiples are covered by the old core. Hence for this entire unbounded prime range the first gap is exactly 787080.

The nine primes s<q≤787080 behave differently. Exact height-one results are:

| q | First missing 210-multiple |
|---:|---:|
| 786979 | 67012680 |
| 786983 | 619334491860 |
| 787021 | 13498800 |
| 787043 | 3148110 |
| 787051 | 13499220 |
| 787057 | 11138190 |
| 787067 | 12593070 |
| 787069 | 12593070 |
| 787079 | 11138400 |

These are also the exact **every-height** values. Every fresh prime above s is at least s+4, as s is odd and s+2=173·4549. For these nine q, both new denominations Hq and q² lie above S_1 (use q(q−s)>M and q(H−s)>M). All new divisors at larger heights are at least their minimum. So the entire first-height interval [0,S_1] is stable forever, even though the larger proper sumsets grow. The independent interval replay verifies all nine finite rows and the unbounded remainder follows without a search. It illustrates why the first pair of nearby holes does not measure the first obstruction to the true even excess.

## Consequence for actual odd abundant descendants

If N=Hq^kU is odd and gcd(U,Hq)=1, then H divides N and 210 divides σ(N), so the actual excess E=σ(N)−2N is a multiple of 210. Whenever the relevant row certifies E in the proper-divisor sumset of Hq^k, it also does so in N. Complementation proves N semiperfect. In particular, for the four formerly unsafe near-cap q, nothing with 0<E<619261184220 can be odd weird, at arbitrary k and rank of U. For all 15 over-cap q≤s, the analogous common bound is 0<E<619195984470, set simply by the smallest S_1 in the protected group and the next 210-multiple outside it. For each q and k the table or protected-lattice theorem can give a stronger exact certificate.

This does not imply that an abundant descendant ever attains the first missing number, or that it remains missing after new divisors are added. Large actual excess and missing representations after an arbitrary support order remain open.

## Arithmetic refinement: most first gaps cannot be the actual excess

In fact the quotient E/210 must be a unit modulo 8064. With odd U coprime to Hq,

    E/210 = 8064 σ(q^k U) − 8633 q^k U.

All prime factors of 8064 are 2, 3 or 7. The product 8633 q^k U is coprime to each. Thus an arithmetically eligible positive E is a multiple of 210 with gcd(E/210,42)=1. This is necessary only, not a characterization of attainable excesses. More generally, for G=gcd(2H,σ(H)), a=2H/G, b=σ(H)/G and gcd(V,H)=1, E(HV)/G≡−aV mod b. As gcd(a,b)=1, any prime of b forbidden from dividing V is forbidden from dividing E/G.

All the first missing 210-multiples in the two previous tables, except 619345507830 for q=786941, fail this new test. In particular the highlighted large hole at q=786983 is not a possible actual excess. Replaying with the coprimality condition yields:

| Unsafe inside-band q | First eligible gap at height 1 | First eligible gap at every height ≥2 |
|---:|---:|---:|
| 786887 | None in [0,S₁] | 54582987367650 |
| 786941 | None in [0,S₁] | 619345507830 |
| 786959 | None in [0,S₁] | 8764309656690 |
| 786971 | None in [0,S₁] | 1332753488850 |

For the repaired band, these give necessary lower bounds on the **actual** positive excess of an odd weird coprime descendant. The common bound at all heights for these four q improves to E≥619262090790. At height one this is the first arithmetically eligible value past S₁ of the smallest q in the four-prime set, not a claimed hole in that height-one sumset. For all fifteen over-cap q≤s the corresponding common bound becomes E≥619195984890. The height ≥2 values in the right column are exact holes, and the denominational stability verification applies to this refined column as well.

For q>s, the first arithmetically eligible E above s is 787290; hence for every prime q>787290 this is the exact first eligible gap at every height. The remaining primes s<q≤787290 give the following exact values. Except for two marked rows the same value applies at every positive height.

| q | First eligible gap at height 1 | First eligible gap at every height ≥2 |
|---:|---:|---:|
| 786979 | None in [0,S₁] | 619334492910 |
| 786983 | None in [0,S₁] | 619337640390 |
| 787021 | 55210890 | 55210890 |
| 787043 | 12592650 | 12592650 |
| 787051 | 619320319590 | 619320319590 |
| 787057 | 67019190 | 67019190 |
| 787067 | 59029950 | 59029950 |
| 787069 | 68474910 | 68474910 |
| 787079 | 619398235050 | 619398235050 |
| 787091 | 11138610 | 11138610 |
| 787099 | 619360451430 | 619360451430 |
| 787123 | 12593910 | 12593910 |
| 787139 | 3148530 | 3148530 |
| 787153 | 3148530 | 3148530 |
| 787181 | 3148530 | 3148530 |
| 787187 | 1693650 | 1693650 |
| 787207 | 1693650 | 1693650 |
| 787217 | 787290 | 787290 |
| 787243 | 1693650 | 1693650 |
| 787261 | 1693650 | 1693650 |
| 787277 | 1693650 | 1693650 |
| 787289 | 1693650 | 1693650 |

The modular replay now handles all digits in a fixed residue c mod 210, not just their least representative. Within a constant-option interval the promising pairs are c=c₀+210i and v=v₀+210j. Their normalized target differs by i+qj. The eligibility filter therefore has period 42 in both dimensions. The least eligible candidate is obtained by checking at most the first 42 indices each, respecting finite interval endpoints; lexicographic priority on j before i is valid since the digit width is less than q. All reported height-two first gaps are below min(Hq²,q³), and the finite test already includes all smaller eligible values. This proves their invariance at all higher exponents. The independent audit also checked the governing excess congruence and first-height overlapping ranges directly. Its separate [786983 replay](check-admissible-gap-786983.py) verifies that no eligible hole occurs through S₁, and that the first eligible value above S₁ remains below both q² and Hq, explaining the exact transition.

All results concern necessary representability in the old enlarged core. A missing arithmetically eligible value may never be an actual excess and may become represented after more prime powers are added.
