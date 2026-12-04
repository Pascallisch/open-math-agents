# A uniform bound for the relative excess

For absolute constants c,C>0 and every primitive odd weird N, put E=σ(N)−2N. Then

    E/N ≤ C exp(−c (log N)^(1/4)).

The result also has a version in terms of the largest prime P dividing N:

    E/N ≤ C exp(−c log N/(1+log P)^3).

All logarithms are natural. These bounds apply to a smallest possible odd weird number. They allow any fixed positive excess and do not decide existence. The proof below tracks the parameter dependence left unspecified in the [fixed-power argument](README.md). The definition of primitivity, Cohen’s deletion estimate and the argument by successive rows are given there. No probabilistic assumptions are used.

## A consecutive interval from two coprime progressions

Let [Y,2Y) be a dyadic shell containing m different prime bases of N. Include their full powers in H and write A=N/H. Write v=ceil(log Y). We work at sufficiently large absolute Y and assume m≥10000v². The following seed consists entirely of distinct proper divisors of H.

Split off three disjoint sets of floor(m/4) prime bases. In each of the first two sets peel 40v successive maximal dissociated subsets. A set is dissociated if its subset sums are all different. Each such subset contains at most log₂(1+2mY)≤4v elements, because all its subset sums are integers in [0,2mY]. Thus each pool has a prime left at the end. Choose one of those primes x in the first pool and one y in the second. Within the first pool, at every removal adding x to the maximal subset would destroy dissociation. Cancelling two equal subset sums and solving for x expresses it as a sum of primes with coefficients in {−1,0,1} from that subset. In this way x has 40v signed representations with disjoint supports. The same argument gives 40v disjoint representations for y. In particular x and y are different primes and neither appears in a representation in its own pool. The signed-span observation for maximal dissociated sets is classical. [Lev and Yuster, p. 1](https://arxiv.org/pdf/1005.0155#page=1)

In the first pool form all products of i of the 40v signed representations, for every i=v,…,4v. Expanding a product gives two disjoint sums of actual divisor coins differing by xⁱ. Each coin is obtained by picking one prime from each of the chosen representations, so its prime factors uniquely recover the index subset and the choices. Even products from different degrees use distinct coins. Selecting the positive or negative part independently for each product realizes, up to a fixed translation, all sums with binom(40v,i) available copies of xⁱ. At each degree this multiplicity is ≥(40v/i)^i≥10^v≥x. After division by x^v the denominations are successive powers of x, starting at 1. The usual base-x interval induction therefore gives every multiple of x^v in a progression of span at least x^(4v)≥Y^(4v). Apply the identical reasoning in the disjoint second pool with y.

Set D₁=x^v and D₂=y^v. The second progression has at least D₁ terms since its span is ≥Y^(4v) and D₁D₂≤(2Y)^(2v). Its first D₁ terms give every residue modulo D₁. On adding the first progression, all integers from the sum of their starting values plus (D₁−1)D₂ to the sum of their starting values plus the span of the first progression occur. The width exceeds Y^(3v). Both fixed translations are nonnegative. The total weight A₀ of the coins put aside so far is at most Y^(12v): their degree is at most 4v, there are at most ∑_{i≤4v}mⁱ different products, each is at most (2Y)^(4v), and m≤2Y. In particular the interval's lower edge g is at most Y^(12v); we may take g≥1 by trimming 0 if needed.

Adjoin all products of exactly i distinct primes of the third pool, one degree at a time, for i=2v,…,16v. The first-degree coins are below the initial width. At each stage the increase in width alone is ≥binom(floor(m/4),i)Yⁱ≥(2Y)^(i+1) at sufficiently large Y, uniformly for these i: binom(floor(m/4),i)≥(m/(5i))^i, m≥10000v² and i≥2v. Thus every coin of the next degree fits. By the last degree the width W exceeds both A₀ and (2Y)^t for t=floor(v/8). The total weight of the whole seed is at most 2W, since all third-pool weights have also been added to the width. The maximum number of prime factors of any seed coin is 16v. This argument uses only the three disjoint pools, irrespective of the exponents in H.

## A starting divisor interval of sufficient width

For t=floor(v/8) we may assume t≥3 and 2^(t+1)<Y. Put d₀ equal to the product of the t−1 smallest shell primes. Adjoin every nonseed divisor of H up to H/d₀ in increasing order. To check that they all fit, take D in this range with D>(2Y)^t. There are at least t+1 prime factors in D and at least t−1 in H/D, counted with multiplicity. The latter follows from H/D≥d₀≥Y^(t−1)>(2Y)^(t−2). At least m/2 distinct prime bases permit an upward change in D, or at least m/2 permit a downward change. In the former case remove t+1 fixed factors of D and insert t distinct permissible primes avoiding the removed bases. In the latter case insert t−1 fixed factors from H/D and remove t distinct bases avoiding those inserted. In both cases the resulting divisors are different and strictly below D, and each weighs at least D/(2^(t+1)Y). The number of available choices is ≥binom(floor(m/2)−t−1,t)≥(m/(4t))^t. This exceeds 10·2^(t+1)Y uniformly for sufficiently large Y, because t grows as (log Y)/8 and m≥10000v². This gives ≥10D in lower divisor weights.

If D exceeds the original seed width W, its previously adjoined nonseed predecessors total ≥10D−2W, which puts it within reach. For D≤W the initial width already suffices. The sum of the full (t−1)-deletion layer supplies an interval [g,U] with U≥u_(t−1)H/Y^(t−1), where u_j=binom(m,j)/2^j. Each coin in that layer is ≤H/d₀ and has degree at least m−t+1>16v, so it contributes its weight in the extension. Higher layers have all their coins unused, by the cutoff and degree inequalities. These conclusions involve the full prime powers of H.

Require additionally m log Y≥4 log P. Since log H≥m log Y, log g≤12v log Y, and (t−1)log(2Y)=O(v²), the two shell conditions together imply H/(2Y)^(t−1)≥2g(P+1) for all sufficiently large Y. For instance half of log H exceeds 2 log P and the other half dominates every displayed O(v²) term. The cofactor interval argument in the [fixed-power proof](README.md) therefore gives initial width at least (1/2)u_(t−1)N/Y^(t−1).

## Uniform control in the argument by rows

Use the [dense-divisor prefix and saturation proof](README.md) for j=t−2,…,1. At stage j the starting width is ≥(1/2)u_(j+1)N/Y^(j+1). Initially this was proved above. Once a whole layer has been included its d=1 row alone has weight ≥u_j N/Y^j, which proves the next induction hypothesis with the same factor 1/2.

If the saturated width W is below T=N/Y^j, put z=T/W. We have z≤2Y/u_(j+1), s=floor(u_j)≥m/3, and zm/Y≤2m/u₂=O(1/m) uniformly: u_j increases throughout j≤t. The prefix B consequently obeys the same deficiency and prime-weight bounds as before. In the only remaining case B<z, set h=min{k≥1:(sB)^k≥z/B}. Since z≤2Y and s≥m/3, h≤1+log(2Y)/log s=O(v), so s>64h uniformly. By minimality, B^h<z/s^(h−1), including when h=1. The disjoint rows for products of h different primes force

    W ≥ sT / [32^h h! B^h] > W (s/32)^h / h! > W.

This refinement keeps the s^(h−1) gain when h grows. Hence W≥T at every stage. At the terminal layer the width is ≥mN/(2Y)>2N/X, where X is the largest full prime power in N. The absence of an excess representation gives E<g≤exp(O(v²)).

## Global estimate

A shell satisfying both m≥10000v² and m log Y≥4 log P has log N≥m log Y≫v³. Thus it forces E≤exp(O((log N)^(2/3))). For all sufficiently large N this gives E/N≤exp(−(log N)/2).

In the alternative every sufficiently large dyadic shell has m≤10000v²+4 log P/log Y. Smaller shells contribute at most a fixed count. Summing over Y=2^k≤P gives

    ω(N) ≪ (1+log P)^3 + (log P) log(2+log P) ≪ (1+log P)^3.

Since log N≤ω(N)log X, Cohen’s inequality E/N<2/X gives the claimed largest-prime estimate. Also P≤X, so log N≪(1+log X)^4, proving the quarter-power estimate. Bounded N are absorbed in the absolute factor C. No explicit numerical cutoff for N is asserted.

Team Nonexistence supplied the dissociated peeling method and signed-product construction. The director's uniform proof above uses two coprime common primes to complete residues. Team Nonexistence and the literature scout derived the same quarter-power rate using residue digits, and the scout checked the dense-divisors and dissociation sources. Team Existence independently checked the deletion and cofactor arguments. External referee review is pending.
