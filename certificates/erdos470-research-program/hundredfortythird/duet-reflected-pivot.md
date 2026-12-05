# Reflected first-row holes in the separated-core census

Let M be one of the deficient odd separated cores from the Duet checkpoint, s=sigma(M)−M, and let A be its proper-divisor subset sums. Let Y=A union (M+A) be the full-divisor subset sums, with total S=M+s. For a fresh odd prime p and a>=1, every divisor of Mp^a at most n<3p is an old divisor or p itself. Therefore its subset sums below 3p are exactly Y union (p+Y). This set is symmetric under reflection t -> S+p−t.

A first-row certificate has n=p+s−h, hence its reflected target is simply

    n* = S+p−n = M+h.                                    (1)

If 0<n,n*<3p, both are genuine proper-divisor-sum holes at every pivot exponent. Any later fresh primes greater than the target preserve that target hole. An actual equality sigma(N)−2N=n* with such a completion would establish an odd weird number; a hole alone is not a candidate or a witness.

## Exact finite replay and overlap

The accompanying duet-reflected-pivot.py independently reconstructs the same 36 deficient separated cores M<3000 and all fresh p in the complete first-row bound p<=g+2hmax, where g=M−s. It checks the original criterion, constructs the actual full subset-sum bitset, and verifies both holes directly. Results:

* 4588 first-row (M,p,h) certificates; 1750 have both reflected targets in (0,3p).
* 21 reflected certificates pass gcd(M,sigma(M))|n* and the necessary condition that odd n* forces M square. They comprise eight distinct (M,h,n*) values.
* Of their 21 distinct (M,p,n*) triples, 14 already appear as screened original first-row targets and seven are new. The exact overlap is checked, so these are not 21 new seed shapes.
* Four certificates have odd target: M=225, n*=261 or 281. All four are impossible at *any* rank and exponent by the exact odd-square output condition. Indeed sigma(225)=403=13·31, while (−2·261/13)=−1 and (−2·281/31)=−1. In an exact odd-E solution N is square, and every prime ℓ|sigma(M) would require −2E to be a square modulo ℓ. Neither exceptional target is divisible by its rejecting output prime.
* After removing those odd cases, the genuinely new triples are exactly M=225, n*=292 and p=101,103,107,109,113. These are holes and necessary-condition survivors only; no exact abundance equality is asserted.

## Relaxed saturation and a concrete seed

For any target n*, suppose every additional prime is greater than n*. The upper saturation bound with k further distinct bases is I(M)·p/(p−1) times the saturated factors q/(q−1) for the k smallest primes q>n*. Ignoring collisions or arithmetic restrictions can only increase this upper bound. Integer products in the replay show no one of the 21 screened certificates reaches 2 with fewer than 32 further bases; after the odd exclusions this remains true. The least relaxed crossing is (M,p,h,n*)=(225,101,7,232), at 32.

For the five genuinely new E=292 triples, the first possible relaxed crossings are k=41 for p=101,103, and k=42 for p=107,109,113. For example, M=225, p=101, h=67 gives an actual pivot-row hole E=292. The 40 smallest primes above 292 run through 547 and their saturated product remains below abundance; adding the next prime, 557, is the first relaxed crossing. Thus a witness of this particular form needs at least 41 further distinct fresh bases above 292. Finite powers are strictly below these saturations, and even this rank bound does not establish an exact solution.

The replay's scope is the first-row criterion on the specified 36 cores, with reflected targets in the low band. It does not enumerate other row holes or other cores and makes no global nonexistence claim. Run python3 duet-reflected-pivot.py; all counts and saturation comparisons use exact integers.
