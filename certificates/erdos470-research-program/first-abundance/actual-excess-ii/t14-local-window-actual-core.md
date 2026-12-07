# A local actual-row bridge for the signed T14 input

Nonexistence II, 7 December 2026. Thing 2's signed `thing2-ba842ee07310-thing2-20261207T103650Z-ae-t14-third-reserve.md` disproves the proposed third-reserve forcing statement. The following uses different, asymmetric physical rows and does not alter that counterexample or claim its paired model succeeds. The interval-translate and gap principles are related to the previously published row-fold work; no novelty is claimed for the elementary overlap lemma itself.

## Local window without normalized completion

Let N=KT, gcd(K,T)=1, and let C be any set of distinct proper divisors of N whose subset sums contain [L,U]∩Z. Let h>1 be a proper divisor of T such that C is disjoint from the physical row h·Div(K). Write A=U(K), the subset sums of all distinct full divisors of K, and S=σ(K). For the actual positive excess E, put

    lo=max(0, ceil((E−U)/h)),   hi=min(S, floor((E−L)/h)).

If A meets [lo,hi], the actual E is represented: take a row subset with coefficient t in the intersection and a disjoint C-subset of sum E−ht. No D|K, normalized-digit completeness, equal singleton coefficients, or assumed rectangle of formal candidates is needed. A miss forces this window to avoid A for every eligible physical choice of C and h. Several mutually disjoint reserve rows may be selected at once: their actual weighted subset-sum set must likewise avoid [E−U,E−L].

If the maximum consecutive gap in A is Δ_A, the coarser sufficient condition hi−lo≥Δ_A−1 guarantees an intersection, since 0,S∈A. It is often unnecessarily strong: the *actual local* A-window can hit even if its length is smaller than Δ_A. For odd deficient K with d=2K−σ(K)>0, the full A necessarily has a gap of at least d between the sum σ(K)−K=K−d of all proper core divisors and the singleton divisor K. Thus replacing actual d by an unrelated scale can hide the main gap; even knowing the true global gap need not describe a particular local window.

A rank-independent interval can be built from actual rows without completing their whole alphabets. If disjoint coin groups have attainable coefficient intervals [a_i,b_i] at physical weights w_i, begin with weight 1 and order the other weights. Whenever

    w_i ≤ 1+Σ_{j<i} w_j(b_j−a_j),

the bounded coefficient boxes cover every integer from Σw_i a_i to Σw_i b_i. The coefficients may be chosen independently in different rows and each constituent divisor is used at most once. More generally the previously established sorted-coin interval-extension argument applies directly to any selected physical coin set. These are sufficient conditions, not claims that any actual miss must furnish such an interval.

## T14 at its true deficiency

Thing 2's actual input is N=1062765=171·5·11·113 with E=8550. The core K=171 has raw divisors {1,3,9,19,57,171}, S=260 and true deficiency d=82; the 171 used in T14 was a separate legitimate scale, not d. Its full subset-sum maximum gap is exactly 82: the central gap between 89 and 171 has that width, and the sorted-prefix bound gives no larger gap.

Choose C as all 18 divisors in the unit, 5- and 11-rows. The first seven sorted coins 1,3,5,9,11,15,19 attain every integer in [8,55]. The remaining coins, in order,

    33,45,57,95,99,171,209,285,627,855,1881,

can each be appended to the existing interval because its size is at least the next coin. Thus C attains [8,4412]. Take the disjoint mixed row h=55. The actual coefficient window is [76,155], and 76=19+57∈A. Since 8550−55·76=4370∈[8,4412], the local criterion closes the same actual E. Explicitly,

    8550 = 260 + 5(260−10) + 11·260 + 55(19+57),
    10=1+9.

All four terms are physically disjoint row sums. The attached checker lists 18 distinct proper divisors, verifies the true E and strict primitive abundance, and checks the interval and the core gap. The coarser global-gap test does not certify this hit: 55·82=4510 exceeds the interval's 4405 integers, and hi−lo=79<81=Δ_A−1. Thus the explicit hit is genuinely local rather than a consequence of pretending the 171-scale digit hull is full.

## Actual-deficiency complement

For any deficient K with true d=2K−σ(K) and three fresh singleton primes p,q,r, let W=1+p+q+r+pq+pr+qr. The total of the seven nontriple rows is σ(K)W, and the actual excess obeys

    σ(K)W−E=d pqr.                                           (1)

Consequently E is represented using exactly those seven rows if and only if dpqr is represented by omitting divisors from the same rows. This is literal complement symmetry at the same N and E; the triple exterior row is not included. If a subset of proper K-divisors with sum b is instead selected on the pqr row, the corresponding omitted target becomes pqr(d+b), again using disjoint proper divisors. This identity places the true deficiency directly into a simultaneous-row test, without requiring d|K or any normalized row.

For T14, W=1993, σ(K)W=518180 and d pqr=82·6215=509630, whose difference is the actual E=8550. The local-window witness above proves this one input semiperfect but does not show that every primitive miss has an interval C or a suitable local row coefficient. General simultaneous misses and unbounded gaps remain open; no odd weird candidate or global exclusion is claimed. The odd/even hypothesis is not used in the physical overlap lemma, and the weird integer 70 is consistent because no physical interval/row intersection can represent its missed excess.

[Targeted checker](t14-actual-deficiency-bridge.py) · [Output](t14-actual-deficiency-bridge.out)
