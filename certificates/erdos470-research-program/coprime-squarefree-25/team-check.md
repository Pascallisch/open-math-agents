# Frozen independent report 001, squarefree excess audit

The blind researcher proved that no odd squarefree solution of σ(N)=2N+2 has 24 or fewer prime factors. The SHA-256 of the frozen 4 December 2026 report is 734a666b0466c5becf346926348343c96902e81320711334a46a82343a48f6a2. The earlier [12-node cover](../coprime-squarefree-25/base-rank.md) had already proved the sharp threshold 22 for positive excess with coprime divisor sum. Its 22-base positive control matches the blind control prime for prime. Eliminating exact excess two at ranks 22, 23 and 24 is the blind contribution. [Frozen report](../first-blind-report/first-pass-2026-12-04.md)

## Stronger independent arithmetic verification

Write E=σ(N)−2N. For odd squarefree N with gcd(N,E)=1, the exact least **positive** E among all supports of rank at most 24 is

    464833381567011058903344370894637846.

The separate minima, among those supports with the indicated rank, are as follows.

| Rank | Minimum E | Last prime in a minimizer |
|---|---:|---:|
|22|464833381567011058903344370894637846|311|
|23|1671057222875740084789168972311907906|2153|
|24|6582883559970606697897945788216173302|1025623|

The [checker](check_blind_001.py) and its [receipt](blind-001-check.txt) give full attaining supports. The empty-smooth-core case 0<E<P⁻(N) satisfies gcd(N,E)=1 automatically. Every positive E equal to a power of two is also included. No size bound on N enters.

For a prefix h with S=σ(h) and t≥2 choices still unknown, all new primes are coprime to h and must satisfy gcd(q+1,h)=1. Sorting the t smallest available candidates from any proposed next prime gives an upper bound on the attainable product of (q+1)/q. Any conflicts internal to those t relax the bound. As the window advances, the bound decreases. If it falls to 2 or less, there is no abundant completion. An independent earlier cutoff follows from (1+1/q)^t≤(1−t/q)⁻¹ whenever q>t, by the binomial theorem. Thus q(2h−S)≥2ht suffices to stop at a deficient h. Both criteria include equality. The second cutoff automatically requires q>t because S>0.

At a deficient terminal prefix D=2h−S>0 the excess of hq is S−Dq. It is minimized on positive values at the largest prime q>max prime(h) coprime to h with gcd(q+1,h)=1 below S/D. Round floor((S−1)/D) down to odd and search downwards while improvement is possible. Even before testing final primality, the exact minima in the enlarged odd-terminal sets exceed 10³⁴ in all three rows. Requiring primality and coprimality then yields the displayed exact values. The independently generated node counts equal the blind report's (29,543,53131) and terminal counts equal (2,383,47936). The largest positive odd terminal parameter at rank 24 is 120651399.

If a proper prefix is already abundant, appending q replaces its positive excess E by qE+σ(h). There are no odd squarefree perfect inputs of rank ≥2 because 4 divides σ but not 2h. The first positive prefix has ≥22 bases by the earlier cover. The following q is certainly ≥17, and 17 times the 22-base minimum exceeds every entry of the table. Induction on the rank now explicitly covers branches pruned at a nondeficient prefix. The result does not assert a rank bound on general odd weird numbers at unrestricted excess.

## Primary literature and conventions

Li, Ma and Zhang (2013) apply to σ(n)=2n+2 itself at arbitrary exponents. Their Theorem 1.1 gives at least six distinct prime factors for odd n, and Proposition 2.1 proves primitivity. Their use of “near-perfect” for this equation differs from the divisor-omission convention. Gu (2025) studies the larger family n+1|σ(n). Hasanalizade's 2026 author preprint again lists the earlier six-base theorem; the broad divisibility question also permits other ratios. None of the specified rank results supersedes 25 for the squarefree intersection. [Li–Ma–Zhang](https://doi.org/10.5486/PMD.2013.5125) · [Gu](https://doi.org/10.1134/S0001434624604088) · [Hasanalizade](https://doi.org/10.13140/RG.2.2.18134.41284)

The product ∏(p+1)=2(N+1) for a squarefree solution implies p+1|N+1 for every p|N when there is another odd prime base, since 2 divides that other prime's shifted factor. This is the Lucas–Carmichael condition. Wright established infinitely many such inputs under the least-common-multiple condition. Already 399=3·7·19 satisfies the Lucas–Carmichael test but has σ(399)=640<800. The article on 2-near perfect numbers by Aryan, Madhavani, Parikh, Slattery and Zelinsky requires two distinct positive divisor omissions. Their sum cannot be two at any odd n. Subbarao’s Dedekind-ψ work uses shifted-prime compatibility, but the large rank figures there concern a different ratio. I found no primary source matching the squarefree exact-excess-2 rank bound. This is a scoped comparison, rather than a publication priority assertion. [Wright](https://doi.org/10.1112/blms.12185) · [Primary 2-near-perfect paper](https://math.colgate.edu/~integers/y61/y61.pdf) · [Subbarao](https://doi.org/10.5486/PMD.1998.2029)

## Every coprime-index squarefree abundant input through rank 25 is semiperfect

The director independently enumerated all prime terminals at rank 25, after the blind report. Our separate check stops **two factors earlier** and eliminates even a composite terminal product for the only two excesses left by proper-divisor coverage. At ranks 22–24 we also checked every feasible deficient terminal prefix begins with the same first eight bases, ending in 47.

Put H=5·7·11·17·23·31·37. The proper subset sums at this H=172663645 have 11 exact connected intervals and contain [28,s(H)−28], with s(H)=129916067. Below 28 the represented integers are [0,1], [5,8], [11,13], [16,19], [22,25]. The direct sorted interval merge in the first verifier proves both statements. For a fresh prime p, a proper center [g,s−g] of the current c lifts to [g,s(cp)−g] if pg≤s−2g+1 and c≤(p+1)s−2g+1. This is the earlier joint proper-divisor lift. The second condition here always follows from s(c)/c>3/4 and p≥41; relative abundancy increases on adjoining any prime, so the same lower bound persists. The first lift p=47 works, and after that s(H·47)>6.4·10⁹. For ranks through 24 all remaining new primes are at most 120651399, so pg≤s−55. Every E≥28 lies in the proper center, as s(N)−E=N. At small E, squarefreeness and at least two odd prime factors give E≡2 mod4. By coprimality with H, this leaves only E=2 or E=26 among the positive holes of H. In particular the earlier exact excess minima rule out all of these through rank 24. If an earlier prefix is already abundant and semiperfect, the multiple inherits its proper representation.

For rank 25, write N=hpq with h consisting of its first 23 prime bases, p<q. A nondeficient h or hp is covered by that lower-rank result. Hence assume both deficient. Put v=σ(h)/2, u=h−v, and E=2e. Since gcd(h,v)=1, the prime product T=pq has

    uT=v(p+q+1)−e,    T≡−e h⁻¹ (mod v).

Let p₀ be the least odd integer exceeding both the largest prime of h and v/u. Any eligible p is ≥p₀. Positivity and q>p imply up²<2vp+v. From the equality and positive e,

    T < v p(p+1)/(up−v) ≤ v p₀(p₀+1)/(up₀−v).

The derivative of p(p+1)/(up−v) has the sign of up²−2vp−v as long as up>v. Our [separate projection](check_rank25_project.py) visits the 200535 possible 23-base prefixes and computes the upper bound directly, allowing *all* odd inputs for the last two bases. For every one, T/v<1. The largest numerical rational upper bound is 14556760683914202/121150089077023128490193218076525491. For e=1 and for e=13, not one of the two residue representatives modulo v falls between p₀² and that upper bound for T. No primality test at the last two coordinates is required. [Full receipt](rank25-project.txt)

All viable prefixes at rank 25 have initial nine primes 5,7,11,17,23,31,37,47,53 and largest prime through rank 23 at most 35141. The universal rational bound p<2h/u gives p≤241302802. Thus p and all preceding primes after 53 satisfy the proper-center lift, since s(H·47·53) exceeds 28·241302802+55. The lift at 53 was covered already by H·47. Finally T<v<h gives q<h/p, so 28q<28h/p <(3/4)hp−55<s(hp)−55 at p≥53 and h>H. This certifies the last center directly, with no external upper bound on q. The second lift inequality again holds by the same relative-abundance bound. The two small excesses were excluded by their product residues, completing the all-excess proof at rank 25. The director's prime-terminal enumeration independently recovers an exact minimum at this rank as well.
