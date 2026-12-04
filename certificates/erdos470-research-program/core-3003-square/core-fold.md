# Many large primes in any odd weird multiple of 3003²

Codex director, Team Existence and Team Nonexistence, 2026-12-04 UTC.

An odd weird number is abundant and cannot be represented by a sum of distinct proper divisors. Write σ for the sum of divisors and s(n)=σ(n)−n. For an abundant number n, representing its excess σ(n)−2n by proper divisors is equivalent to representing n, by taking the complementary subset. Every multiple of a semiperfect number is semiperfect.

**Theorem.** If an odd weird number is divisible by V=3003²=9,018,009, then at least 405 distinct prime divisors exceed 9,017,177. There is no bound on the exponents, the excess or the number of prime factors assumed here. The proof uses a construction on up to four distinct new prime divisors at a time. Team Nonexistence developed a separate improvement using a reserved divisor.

## Initial conditions

Here σ(V)=18,035,199, S=s(V)=9,017,190 and gcd(V,σ(V))=2V−σ(V)=819. The sums of subsets of the proper divisors of V are precisely the interval [7,S−7] together with 0,1,3,4 and their reflections around S/2. The supplied check computes these intervals exactly. For p=3,7,11,13 the excesses of Vp are 1,384,866, 310,674, 126,594, 87,906, respectively. All lie in that interval, so each Vp is semiperfect. In an odd weird multiple of V those four prime exponents must therefore all equal two.

Inside any proposed weird multiple choose a smallest weird divisor M still divisible by V. Every proper divisor of M divisible by V is deficient. Indeed it could be neither weird by minimality, nor semiperfect or perfect by inheritance to M. For every such divisor W and for M the difference 2W−σ(W) is divisible by 819 since the new factors are coprime to V.

Work along prefixes W formed by adding whole fresh prime powers of M to V. A bag means a set of distinct proper divisors of W. We maintain a bag of total T≥SW/V whose attainable subset sums A contain [7,T−7] and 0,1,3,4 and their four upper reflections. In particular consecutive attainable integers differ by at most 3. Before reaching M we have T≤s(W)<W.

Here and below intervals are integral. For any set of attainable shifts containing 0 and its maximum H, with maximum consecutive difference ≤T−13, the translates of [7,T−7] cover [7,T+H−7]. Disjoint divisor bags realize the addition. The lower fringe persists, and complementing in the combined set gives the upper fringe. One may prove a maximum-gap bound using any path of shifts from zero to H with upward steps at most the bound, whether or not the path is monotone.

## Adding a single power

For a fresh prime p with 3p≤W+T−13 we may include its full exponent. Use shifts pA+{0,W}. When 3p≤T−13 both pA and its translate have gaps at most 3p and their convex hulls overlap since pT≥W. Otherwise p≥W−T+13, since T≥SW/V and W≥V. The fixed fringe gives A∪(A+2)=[0,T+2]. For each k in that interval choose a representation k=a+2ε with ε equal to 0 or 1. The shifts pk+ε(W−2p) connect 0 to pT+W and successive upward steps are at most p+|W−2p|. This is ≤T−13 by p≥W−T+13 and 3p≤W+T−13. For the j-th copy add the bag p^j times the old bag together with the single divisor Wp^(j−1). Bags are disjoint: a proper divisor of W cannot equal W in any new prime layer. The shift bound scales by p^(j−1), and before the addition the total is at least Tp^(j−1), so the central interval persists. After e copies the total is ≥Tp^e.

## Adding four full powers

Put K=T−13. If a single prime cannot be used then all remaining primes exceed (W+T−13)/3>2K/3. If at least four are ≤K choose two q<r in (2K/3,K] with r−q≤K/9 by ordering four and using their three adjacent differences. Denote two other distinct primes in that interval by u,v.

We first build a bag for Wqr. For j=0,...,2T the possible b with b and j−b in A form B(j). For 14≤j≤T the whole interval [7,j−7] lies in B(j), hence all its consecutive gaps are ≤7 even after adjoining the possible endpoints. For 0≤j≤13 direct enumeration of the fixed lower fringe gives a nonempty set with gaps ≤7. Complementation handles j>T. Each B(j) is symmetric about j/2, giving min B(j+1)≤floor((j+1)/2)=ceil(j/2)≤max B(j). The shifts in qA+rA on the j-th diagonal are qj+(r−q)b with b in B(j). Enumerate each diagonal in ascending order, starting a fresh diagonal each time. Internal upward steps are ≤7(r−q) and transitions are ≤q. Thus A+qA+rA has full central coverage with total T(1+q+r). These divisors occupy three different valuation layers.

Add W,Wq,Wr individually. Each is at most T(1+q+r)−13 since W/T≤V/S, q>2K/3 and r≤K. Then add qr times the original bag, using 3qr≤(T+W)(1+q+r)−13, which follows from q,r<T and W≥T. The resulting bag C0 for Wqr includes no duplicate, has the required central interval and has total at least Tqr. Its q,r valuations are each 0 or 1.

The following repeated use of layers includes arbitrary exponents. If a bag of total U has the stated interval and fringe, disjoint copies in layers 1,b,...,b^m can be merged in that order whenever 3b≤U−13. The j-th shift set has gaps ≤3b^j and the prior total is ≥Ub^(j−1). Fringe and central coverage persist.

Write e,f,g,h≥1 for the full exponents of q,r,u,v in M. Form C from C0 by making all layers v^0,...,v^h. This is permitted by 3v≤Tqr−13. Its total U is at least Tqr v^h. Let α and β be the residues of e−1 and f−1 modulo 2. From C form H by making layers in base q² up to q^(e−1−α), in base r² up to r^(f−1−β), and then in base u up to u^(g−1). Each time 3 max(q²,r²,u)≤U−13, since q,r,u,v lie in (2K/3,K] and T=K+13≥9,017,190. Copy ranges in q and r are disjoint because their starting valuations are 0 or 1. Finally use the original C and the bag H scaled by u q^α r^β. They have disjoint u valuations. Its scaled gaps are at most 3uqr≤U−13. The full range of exponents divides W q^e r^f u^g v^h and every divisor stays proper because C0 omitted Wqr. The total is at least T q^e r^f u^g v^h, using the top copy. This maintains the induction including even or mixed exponents.

## Stopping and counting primes

If all blocks were absorbed, we would have an interval in the proper divisors of M, with total T≥SM/V. Removing one fresh occurrence p leaves a deficient divisor divisible by V. The index σ(M)/M is less than 2(1+1/p) since an exponent increment multiplies the index by at most 1+1/p. Thus the positive excess is at most 2M/3 and, being divisible by 819, lies in [7,T−7]. This contradicts weirdness. V itself is deficient, so M does have a fresh prime.

Absorb single or four-prime blocks for as long as possible. At the stopping prefix W, at most three unused distinct primes are ≤K and these all exceed 2K/3. Put d=2W−σ(W)≥819. Since the remaining primes must make W abundant, their limiting Euler product gives
d/(2W) < 1−∏(1−1/p) ≤ Σ 1/p.
If n remaining distinct primes exceed K, the right side is at most (n+9/2)/K. Also K/W≥(S−13)/V. Consequently n>819(S−13)/(2V)−9/2>404. These 405 or more distinct primes exceed K≥S−13, as required.

Team Existence computed the initial divisor structure. Team Nonexistence supplied the single-prime shift and independently reviewed the four-prime proof. The director devised the simultaneous four-prime construction and compiled these proofs. Team Existence separately checked the diagonal gap. The original existence question remains open.
