# Prime-power deletion denominators never give the exceptional divisor gap

Let h be odd deficient, d(h)=2h−σ(h)>0, and for k|h put

    f_k(h)=1/k + Σ_{t|h, t≤k} 1/t.

For every prime power k=p^a>1 dividing h, one has f_k(h)<2, with no restriction on h, a or p. At k=1 equality holds. Throughout, all prime bases including p are odd.

For the bridge to the divisor-sum problem, let c=h/k be a divisor coin. The difference between c and the sum of all strictly smaller divisor coins, divided by h, equals f_k(h)−I(h), by the involution t↦h/t. The largest gap between successive full divisor subset sums equals the maximum of these coin differences (including the first coin 1). For the upper bound, adjoining a coin to a bounded set of maximum gap Δ leaves gap at most max(Δ,coin−previous total). For the lower bound at a positive coin difference, every future coin is at least as large, so no later term fills the gap up to that coin. Thus the last coin h yields the gap d(h), and any larger gap must now come from a deletion denominator containing at least two distinct primes. This constrains the deficient prefixes used in odd weird-number arguments. It neither establishes the unrestricted gap identity nor supplies an omission of a given excess at an odd abundant number. In particular an odd solution to σ(N)=2N+2 remains outside any automatic additive conclusion.

Reduce to L=lcm{t|h:t≤k}. It is deficient, divides h and gives exactly the same summands in f_k. Write L=p^a U with p∤U; every full power of a prime in U is at most k because it occurred in a generating divisor at most k.

## One prime

Take k=p. The sum is

    f_p(L)=I(U)−Σ_{t|U,t>p}1/t+2/p.

Deficiency of pU gives d(U)/U>2/(p+1). If U≤p and f_p(L)>2 then p d(U)<2U<(p+1)d(U), and d(U)<2 forces d(U)=1. No integer strictly between p and p+1 exists. If U>p and all its primes are ≤p/2, multiply one prime factor at a time until the product crosses p to find a divisor t in (p,p²/2]. The same holds with both a prime ≤p/2 and a prime >p/2, by taking their product. One such divisor contributes at least 2/p², strictly more than 2/p−2/(p+1). In the remaining case all U primes are in (p/2,p); they occur once since their powers cannot exceed p. Then

    I(U)≤∏_{j=(p+1)/2}^{p−2}(1+1/j)=2(p−1)/(p+1)<2−2/p.

The empty product at p=3 is 1. Equality f_p=2 is impossible since only the two copies of 1/p have denominator divisible by p.

## Larger prime powers

Take a≥2 and write A=pσ(U)−2(p−1)U. Deficiency of L gives p^a A<σ(U), by multiplying d(L) by p−1. For x≥1 let T_U(x)=Σ_{t|U,t>x}1/t. Grouping the divisors in f_k by their p-power, with the unit dividend in the top row, gives the exact identity

    k[f_k(L)−2] = (k−1)A/((p−1)U) − Σ_{j=1}^a p^j T_U(p^j).

If A≤0 this is nonpositive. Otherwise use I(U)<2(p−1)k/(pk−1) to give

    (k−1)A/((p−1)U)<2(k−1)/(pk−1)<2/p.

Each U-divisor t in (p,p^(a+1)] contributes at least 1/p to the last sum, by taking the p-power immediately preceding t. There are no ties at exact powers since p∤U. Two such divisors suffice.

Suppose fewer than two exist. If some prime q>p divides U, then q≤k and already contributes. A second distinct prime >p would contribute on its own; q²|U would give q²≤k; any other prime l<p gives another divisor ql≤kp. The only remaining possibility here is U=q. Then I(U)=(q+1)/q≤6/5 and p/(p−1)≤3/2, so A<0. If all U primes are smaller than p and U>p², the first crossing of p in a prime-by-prime chain is strictly below p², and the next step exists and is strictly below p³≤pk. So assume U≤p². A≥1 gives U>k/2 since kA<σ(U)<2U. This forces a=2 and p²/2<U≤p². Since U is then the only divisor above p, dividing by its least prime leaves at most p, so every prime of U exceeds p/2. At p≥5 two such factors already exceed p, whence U has at most two prime factors counting multiplicity. At p≥7 this gives I(U)≤(6/5)²<2(p−1)/p. At p=5 the only smaller available prime is 3, and U≤9 contradicts U>25/2. At p=3, U has no odd prime smaller than p. This exhausts the exceptions.

Finally f_k cannot equal 2: in k f_k, the two copies of 1/k contribute 2 while all other summands have positive p-adic valuation. This proves strictness in every case.

## Appending a large new prime to the deletion denominator

More generally suppose a fixed odd t has a uniform strict margin f_t(U)≤2−δ_t over all odd deficient U divisible by t. For any new prime p>t with 2/p≤δ_t and every a≥1 the denominator k=t p^a has f_k(h)<2 at all odd deficient h with k|h. The lcm reduction gives L=p^a U, since p^(a+1)>k, and t|U. Keeping the top-row sum f_t(U) exact and bounding all incomplete lower rows by full rows yields

    f_k(L)−2 ≤ [f_t(U)−2]/p^a +(1−1/p^a)A/((p−1)U).

The second numerator (p^a−1)A/((p−1)U) is strictly less than 2/p as above. For t=3 the exact margin is 1/3, so every 3p^a with p≥7 is included. For any fixed t with a known universal strict inequality a margin of at least 1/lcm(1,3,...,t) follows from rational denominators. There is no claim here for arbitrary two-prime denominators or all deficient numbers. Team Nonexistence derived the per-denominator bounds from the director's and literature scout's deficient-gap program.

## Prime factors near an arbitrary deletion denominator

An independent sufficient condition applies at every odd k>1 dividing h. If some prime q|h lies in (k/3,k], then f_k(h)<2. For q=k this is the prime result; otherwise q∤k since k<3q and k is odd. In the lcm reduction q occurs exactly once, and the only multiple of q at most k occurring in L is q itself. Write L=qU with k|U. Then

    f_k(L)=I(U)−T_U(k)+1/q+1/k,       I(U)<2q/(q+1).

When k≥q+4, 1/q+1/k≤2/(q+1). At k=q+2 the overrun of this last inequality is exactly 2/[q(q+1)k]. If U>k, a prime-by-prime chain in U gives a first divisor t>k of size ≤k², since every prime of L is ≤k. Thus T_U(k)≥1/k²>2/[q(q+1)k], as 2(q+2)<q(q+1) for odd q≥3. If U=k a putative f_k≥2 requires

    2k/(q+1)<d(U)≤1+k/q.

Both extremes are strictly between 2 and 3. This exhausts the cases. The same argument works whenever the q-row has only q below k and q²>k.

One can enlarge the interval greatly. At every odd prime q≥79 dividing h and every deletion k in [q,53q), one has f_k(h)<2. From q²>k write L=qU and choose t as the largest divisor of U at most k/q, which exists since the unit divisor qualifies. If k=q use the prime case. If t=1 the preceding row argument applies (and k cannot then be divisible by q apart from k=q). If t>1 then t is odd and at most 51 and

    f_k(L)≤I(U)+(1/q)[S_U(t)+q/k]≤I(U)+f_t(U)/q.

Here S_U(t) is the reciprocal sum without the extra 1/t. At every odd 3≤t≤51 the exact deficit 2−f_t(U) is at least 8/315 in all deficient U containing t. For q≥79 this is greater than 2/(q+1) and proves the claim. Thus any failing k≥4134 has no prime of h in (k/53,k].

The finite margin is a statement about all U, not only those up to a numerical size bound. Reduce U to its generating lcm, a divisor of lcm(1,3,...,t) divisible by t. Enumerate all exponent vectors up to these exact caps, retaining all deficient inputs and computing the objective by integers. The worst choice is t=45, U=315. [Arithmetic certificate](check-small-reciprocal-margins.py) and [all 25 maxima](small-reciprocal-margins.txt). [Direct separate spot-check through h≤200000](check-prime-power-reciprocal-gap.py) and [receipt](prime-power-reciprocal-gap.txt).
