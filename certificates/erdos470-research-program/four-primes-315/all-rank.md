# A lower bound on the excess with no limit on the number of additional primes

Let h be odd and deficient, s=σ(h)−h≥30, d=2h−σ(h), and suppose the sums of distinct proper divisors fill [0,s] except for 2 and s−2. Assume d divides 2h. For **every** odd Q>1 coprime to h, regardless of its prime factors and their exponents, if hQ is weird then

    σ(hQ)−2hQ ≥ 2h.

Team Nonexistence found the all-rank central divisibility obstruction. The director and Team Nonexistence independently extended its deficiency-six consequence to all d dividing 2h. Their proofs of the extension use different divisor representations. Team Existence independently reviewed the central obstruction.

Here G forces the small sums 3,5,7 and 14, hence at least one of 315,1155,1365 divides h. Since h is deficient, 5 divides it exactly once: an extra 5 would give an abundant divisor 1575,5775 or 6825. Consequently 6 divides σ(h) and d. The index of h is at least 128/65, the smallest index of these three cores. Write d=2g. Then g is an odd divisor of h, g≥3 and h≥65g. Since d divides both σ(h) and 2h, d divides E=σ(hQ)−2hQ.

Assume 0<E≤S=σ(h). The sums of the full divisor row of h, all proper in hQ, comprise P(h)∪(h+P(h)). Within [0,S] the only missing values outside the interval (s,h) are 2,s−2,h+2,S−2. None is a multiple of d, using h≡g modulo 2g. In (s,h) the only multiple of d is E=h−g. At that value S=2E. If all primes of Q exceed E then E divides 2hQ, hence 2h. Writing h=gL this gives L−1 dividing 2L and thus L≤3, whereas L≥65. Otherwise choose any prime q dividing Q with q≤E. If q>g+2 then the positive odd E−q≤s−3 belongs to P(h) and appending q represents E. If q≤g+2 put y=max(3,ceil((g+3)/q)). Then g+3≤qy≤3g+6≤E−3. Both y and E−qy lie in [3,s−3] and can be represented using proper h-divisors. Place the representation of y in the q row and the representation of E−qy in the original row. The rows have disjoint divisor labels since q does not divide h. This covers every case up to S=2h−d, so the next possible multiple of d is 2h.

Team Nonexistence further characterized the first possible target E=2h. Set L=2h/d. The necessary equation for Q is (L−1)σ(Q)=L(Q+1). Given this equation, hQ is weird exactly when every prime divisor of Q at most 2h belongs to

    {h−2} ∪ {h+2, h+4, …, h+d−2} ∪ {h+d+2},

and h−2 and h+2 do not both divide Q. Indeed for q≤d+2, use y=max(3,ceil((d+3)/q)) to put qy between d+3 and h−3. Both y and h−qy are in [3,s−3]. Represent E as qy+h+(h−qy) using disjoint proper divisors. For larger q≤2h, the odd number 2h−q lies between 1 and S−3. Its omissions in Y(h) give exactly the displayed list. When all qualifying primes belong to the list, their squares, their pairwise products and their multiples by any h-divisor bigger than 1 exceed 2h. Of sums using two distinct listed primes, only (h−2)+(h+2) is at most 2h. With no qualifying primes, the full h row only reaches S<2h. These facts give both directions of the criterion.

For example h=815,634,435=1155·547·1291 has deficiency six. The two successive prime additions satisfy the small-prime lift in the [seven-prime proof](README.md), starting from G(1155) and a deficient intermediate. The four listed numbers h−2,h+2,h+4,h+8 have nontrivial divisors 13421,53,71,13 respectively. Thus at this core a solution of 271878144σ(Q)=271878145(Q+1) with every prime of Q>1631268870 would be an odd weird number. Existence of such a Q remains open. [Earlier divisor-sum work on odd weird numbers](https://arxiv.org/abs/1803.00324)
