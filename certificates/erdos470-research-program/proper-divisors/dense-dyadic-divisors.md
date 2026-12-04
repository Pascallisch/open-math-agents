# Middle subset sums of the proper divisors of a dense dyadic prime product

Let Y≥10 be an integer and let P be the product of arbitrary positive powers of r≥100Y^(3/4) distinct primes in [Y,2Y]. Write S=σ(P)−P and T=5Y³. Then **every integer in [T,S−T] is a sum of distinct proper divisors of P**. The infrequent small Y at which the cardinality hypothesis is impossible do not require special exceptions. In particular, if an odd N is divisible by P and has positive excess E=σ(N)−2N in this interval, removing a representation of E from the proper divisors leaves a representation of N. The cofactor may have arbitrary rank and exponents, and there is no condition on E/N. The proof involves no external density or subsequence results.

### An initial arithmetic progression

Set aside one prime z. Use two disjoint subsets A,B of the other primes, each of size floor(r/4), at least r/5. In the sorted A pair consecutive entries (first with second, third with fourth, etc.). There are m≥r/12 pairs and the sum of their positive gaps is ≤Y. At least m/2 have gap at most 2Y/m≤24Y/r. Some positive integer d≤24Y/r is therefore a common gap of at least t≥r²/(576Y) pairs. By choosing exactly one prime per selected pair, their subset sums include a translate of {0,d,…,td}. Write W=td and use t≥r²/(600Y) below.

Bin B by both residue mod d and the integer part of (p−Y)/W. The number J of nonempty bins is at most

    d(Y/W+1)=Y/t+d ≤624Y²/r²,

since r≤Y (all primes in this interval are odd). If a bin has n elements, pair its smallest floor(n/2) with its largest floor(n/2) in increasing order. The positive differences are multiples of d, at most W, and their total is at least d(n²−1)/4. Within a bin, neighboring elements are separated by at least d. Summing and using Cauchy–Schwarz, the paired differences over B have total at least

    (d/4)(|B|²/J−J) ≥ (3d/16)|B|²/J ≥ d r⁴/(83200Y²).

For the middle inequality J≤|B|/2 follows from r≥100Y^(3/4), since r³≥6240Y² and |B|≥r/5. By choosing one member per additional pair, the progression can absorb each difference: translating a d-step progression by a multiple of d no larger than its width leaves a d-step progression across the full combined width. Thus we obtain [a,a+W₁] in the d-step progression for some a≥0, where W₁≥1000Yd. This construction has used primes only in A and B.

### All residue classes and a wide integer interval

Take d−1 previously unused primes, fewer than r/8 because d≤24Y/r and r²≥192Y. Each is larger than d and is a unit modulo d. The subset sums of these primes cover every residue modulo d. In fact adding a unit q to a nonempty proper set of attained residues increases its size when the old set is unioned with its q-translate; equality would make it invariant under the generator q and hence already the entire cyclic group. For d=1 use the empty subset. Each representative chosen this way is at most 2Y(d−1). For every integer n in [a+2Y(d−1),a+W₁], choose the available representative of n−a modulo d and subtract it to enter the original progression. The resulting contiguous interval has width at least 2Y.

The number of unused primes other than z is at least r/2−1−(d−1)≥r/4. Absorb each unused prime q into the interval by taking its union with the translate by q: the width is at least 2Y≥q. The subset sums of the primes excluding z now contain an interval [L,U] of width at least rY/4. All primes used during construction and absorption are distinct.

### Monotone extension across every proper divisor

Consider as seed coins all primes p|P other than z, and all semiprimes zp with those same p. These are distinct proper divisors since r>2. Their subset sums contain

    [L₀,U₀]=[(1+z)L,(1+z)U].

Indeed the intervals [L+zj,U+zj] for integers L≤j≤U join because U−L≥z. Denote the seed coin sum by A₀ and width by W₀. Then

    W₀≥(1+z)rY/4>4Y²,     A₀≤2Yr(1+z)≤5Y³=T,     A₀≤8W₀.

For any proper divisor D>4Y² of P, the sum of the proper divisors of P strictly below D is at least 10D. It has at least three prime factors counted with multiplicity. Write j for the number of its distinct prime factors. If j≤r/2, remove three fixed factors of D, permitting repetitions, and insert two arbitrary distinct primes outside its support. Every resulting divisor lies in [D/(8Y),4D/Y], strictly below D, and they are distinct. There are at least r²/16 such choices. If j>r/2, choose one fixed prime q whose exponent in D is less than in P (one exists since D is proper); it may already divide D. Remove any two different positive prime bases other than q and insert q. There are at least r²/32 choices, and the resulting divisors lie in [D/(4Y),2D/Y]. In both cases the predecessor sum is at least r²D/(128Y)≥10D. This includes the uppermost proper-divisor layer when only one prime exponent can still be increased.

Now sort every other proper divisor, including 1, and adjoin them one at a time as coins. Inductively the available interval has constant left endpoint L₀ and its initial width W₀ increases by the weight of each coin successfully added. If the next divisor D≤W₀+1, the integer intervals join directly. Otherwise D>4Y², so the predecessor bound applies. The sum of the already appended (nonseed) divisors below D is at least 10D−A₀, and the current width is consequently at least 10D−7W₀>D. Thus this coin also joins. After all proper divisors are used the attained interval is [L₀,U₀+S−A₀]. Since both L₀ and A₀−U₀ are at most T, it contains [T,S−T].

The central statement concerns the proper-divisor total S. The full divisor set of the typically deficient P has an unavoidable missing middle between S and P. The proof does not assume an interval crossing that gap. Fixed small excesses lie below this estimate.


### Folding a completely arbitrary coprime cofactor

More generally suppose proper divisor sums of H contain [g,S−g], where S=σ(H)−H, g≥1, and H≥g. In the application take H to be the full prime powers in P above, g=5Y³, and A the part of N coprime to H, so N=AH. Assume g(P⁺(A)+2)≤S+1, regarding A=1 separately. Then distinct proper divisors of N of the form a d, a|A and d|H proper, represent every integer in [g,σ(A)S−g]. Unique factorization makes these disjoint layers.

Indeed sort the divisors a of A starting at 1. A prefix whose total layer weight is T=S∑a has an attainable interval [g,T−g]. For the next a, the divisor a/P⁺(a) occurs earlier. Hence ag≤P⁺(A)g∑previous a≤T−2g+1. The possible new shifts include 0, a times every integer of [g,S−g], and aS. Their consecutive gaps are at most ag, so the corresponding translates of [g,T−g] join into [g,T+aS−g]. The a=1 layer starts the induction. In the completely general formulation the seed interval must be nonempty, as the shell construction ensures.

If A is deficient and the positive excess E of N is at least g, then N is semiperfect as long as the largest-prime bound just stated holds. Indeed the exact identity

    E=σ(A)S−H(2A−σ(A))

implies E≤σ(A)S−H≤σ(A)S−g. Thus the represented interval contains E and taking the complement of its representing proper divisors in N gives N. This statement only needs the complementary A to be deficient. In a least odd weird counterexample every proper divisor is deficient, since a semiperfect divisor makes N semiperfect and an odd weird proper divisor violates minimality. Consequently any such N with a dense shell H either has E<5Y³ or has an outside prime larger than (σ(H)−H+1)/(5Y³)−2. The upper-excess restriction has disappeared.

### An explicit roughness corollary

As the director observed independently, every odd abundant N whose least prime P₀ is at least 2⁴⁰ must have such a dense shell. Partition into half-open intervals [Y,2Y), Y=2ʲP₀. If each count were less than 100Y^(3/4), then

    log I(N) < ∑_{p|N}1/(p−1)
             < 101 P₀^(−1/4)/(1−2^(−1/4))
             < 101 (20/3)/1024 < 2/3 < log 2.

The estimates use 2^(−1/4)<17/20 and the elementary series log 2=2(1/3+1/(3³·3)+⋯). The exact excess fold was developed from Team Existence's proper-divisor interval recurrence. The dyadic anchor and all-exponent exchanges are Team Nonexistence's. The director independently confirmed the shell steps and supplied the explicit roughness bound. Some abundant numbers have small prime factors, some large-excess candidates have an extremely distant outside prime, and the absolute small-excess regime remains open.

Claude Duet established the central interval and maximum-gap recurrence for a fresh squarefree layer and the deficient-complement inequality in his December 1 gcd-three 105/1155 note. The general prime-power extension, new numerical core and dense-prime constructions in this project build on that earlier work. [Duet’s original proof and verifier](https://github.com/Pascallisch/open-math-agents/commit/64a7ebb1668090739da54276dae17414bccfa017)
