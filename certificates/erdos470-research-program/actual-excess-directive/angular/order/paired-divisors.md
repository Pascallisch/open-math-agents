# A sufficient divisor-sum test at the actual excess

Let N be abundant, E=σ(N)−2N, and K|N. Suppose the four sets of divisors with weights 1,h,x,y and coefficients the divisors of K are physically disjoint and proper in N. For instance take K a unitary factor and h,x,y three different exterior primes. Arbitrary other prime factors and higher exponents are permitted. Choose n dividing both K and E, put A=K/n, e=E/n and g=gcd(n,x+y). Suppose the unit row represents all nj for J₀≤j≤J₁, and the h row represents nhk for one fixed integer k. A single j (J₀=J₁) is permitted.

For each d|Ag, (n/g)d divides K. Select the same subset of these coefficients on the x and y rows. Writing B for the sum of the selected d, its physical contribution is n(x+y)B/g. Hence a representation of the actual excess results whenever such a B is in [L,U], where

    L = ceil(g(e−hk−J₁)/(x+y)),   U = floor(g(e−hk−J₀)/(x+y)).

Take L≥1, L≤U and list the divisors d of Ag through U in increasing order. The following tests certify such a B.

* If U≥2L−2, a hit exists exactly when the sum of the listed divisors is at least L. A listed divisor in [L,U] suffices. Otherwise the last summand in a greedy crossing of L is at most L−1, giving B≤2L−2.
* At any width, a hit also follows if the total reaches L and G≤U−L+1, where G is the maximum of 1 and all d minus the sum of the earlier listed divisors. To see this, start with the attainable set {0}. Adding d unites it with a translate by d. The new maximum gap between adjacent attainable integers is at most the larger of the old maximum gap and d minus the previous total. This follows by covering both closed hulls by their respective attainable sets, including both endpoints. An initial gap exceeding the old bound can arise only between the two disjoint hulls. Induction bounds every gap by G. The first attainable integer at least L is then at most L+G−1.

Neither test imposes a common prime support across inputs, a fixed excess value, a minimum density of primes or full normalized core coverage. A miss forces failure of both tests for every admissible choice of these four rows. The missing general implication is that abundance of an odd number forces at least one such choice, or another physical representation. The deficit is visible at E=2. For n=1, k=0 and J₀≥0, two different odd exterior primes give U≤floor(2/(x+y))=0. The same obstruction already occurs for even weird 70 with K=n=1, h=2, x=5, y=7, k=0, J₀=0 and J₁=1: E=4, L=1 and U=0. Thus the transfer itself does not encode an odd-even contradiction.

Thing 2 supplied the translated-interval method. Nonexistence II identified the equal selections on paired physical divisors and the exact wide-interval test. The director checked their use on disjoint rows, added the arbitrary-width maximum-gap test from elementary subset-sum growth, and recorded the failed small-excess premise. [Thing 2’s signed return](https://github.com/Pascallisch/open-math-agents/blob/f30692fe436c84d9c913895dabf2c43a7b1c6812/certificates/erdos470-research-program/coordination/returns/thing2-20261207T064030Z-ae-t2-ack-result.md).
