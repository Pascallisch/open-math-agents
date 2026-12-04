# Restrictions on odd weird numbers one below a square

Write N=x²−1 for even x≥2, and let E=σ(N)−2N>0. The two odd neighbors x−1 and x+1 are coprime. N lies strictly between consecutive squares, so E is even. In fact N≡3 mod4 and a prime 3 mod4 occurs to an odd exponent, giving σ(N)≡0 mod4 and E≡2 mod4. At E=2 any solution is odd weird. The proper divisors of N are odd and only one can equal 1, so no subset sums to 2. Complementing a subset among all proper divisors interchanges N and E.

### A finite search at every prescribed positive excess

Choose ε=1 or −1 and write x+ε=Aqᵉ with q an odd prime, e≥1, A odd and q∤A. Let F=1+q+⋯+qᵉ. Since qᵉ is an exact prime power in N, F divides σ(N)=2x²+E−2. Reducing qx modulo F gives A−εq, and hence

    F divides R = E q² − 4εAq + 2A².

R is nonzero because R≡2A² mod q. These facts give an effective finite search in all q and e for each fixed A, ε and E, with one explicitly described possible exception.

* At e=1, q+1 divides 2(A+ε)²+E−2. This positive divisor bound vanishes only on the lower side with A=1 and E=2. There x−1=q is prime and the exact remaining equation is σ(q+2)=2(q+1).
* At e=2, put U=E+4εA and V=2A²−E. From q²≡−q−1 mod F we obtain Uq≡V, and F divides V²+UV+U². This is positive. Simultaneous vanishing requires A=2 and ε=−1, whereas A is odd.
* At e≥3, qᵉ<F≤|R|≤E q²+4Aq+2A². Therefore q^(e−2)<E+4A/3+2A²/9, bounding the prime and its exponent. For computation the inequality q³<E q²+4Aq+2A² also bounds the prime directly, and the geometric sum is then tested against the exact R.

Outside the single exceptional case every such block satisfies **qᵉ ≤ (E+8)(x+ε)^(2/3)**. To see this write Q=qᵉ. It suffices to prove Q≤(E+8)³A². At e=1 the linear bound gives Q≤(E+8)A². For e≥3 and q≤A the quadratic bound gives Q<(E+6)A². For q>A it gives q^(e−2)<E+6, hence Q<(E+6)³. At e=2, if Uq≠V then q²<|Uq−V|≤(E+4)Aq+(E+2)A², which implies q<(E+6)A. If Uq=V then U≠0. For A>E, |U|>3A and |V|≤2A², giving q<A. For A≤E, |V|≤3EA and |U|≥1. In either case q²≤(E+8)³A². Multiply by Q² and use AQ=x+ε to finish. There is no assumption of weirdness, minimality, bounded rank or a largest prime.

### At excess two

The same congruence gives F|2(A−εq)². Since 1+q+⋯+qᵉ=0 mod F, reduction modulo gcd(F,A−εq) shows that F divides 2(1+εA+⋯+(εA)ᵉ)². Prime valuations justify the last step even when F is not squarefree.

If x+1=qᵉ, this yields F≤2(e+1)². At e≥3 the lower bound 1+3+⋯+3ᵉ already exceeds 2(e+1)², first at e=3 and then by induction. At e=2 no q²+q+1 divides 18. At e=1 the only odd primes with q+1 dividing 8 are 3 and 7. Their N are 3 and 35 and both are deficient. If x−1=qᵉ, an even exponent would give F|2. At any odd e≥3, (q+1)(q²+1)≤F≤2(q+1)² is impossible for q≥3. Thus a lower prime power must be prime.

If x+1=pq with distinct odd primes p<q, put a=p+1 and b=q+1. Since x=ab−a−b and ab divides 2x², we obtain ab|2(a+b)². Dividing by gcd(a,b)² shows that the product of the two coprime reduced shifts divides 2. Hence b=2a and q=2p+1. Now x=(p+1)(2p−1) and σ(x−1)=(2p−1)². This is odd, so x−1 must be a square. At p=3 it equals 19. For p>3, primality of 2p+1 gives p≡q≡2 mod3, and x−1=pq−2≡2 mod3. This contradiction excludes every squarefree semiprime upper neighbor, at all sizes.

### Computations and credit

The first calculation takes every odd A≤100001 with at least two distinct prime factors and e=1 on either side, at E=2. There are 40,316 such cofactors. The factor-divisor enumeration inspects 6,260,760 even shift divisors and finds 1,785 decompositions satisfying the entire one-sided divisor-sum divisibility test. Direct evaluation of the opposite neighbor rules out each one. The largest N reaching that evaluation is 177747964606515374304241959999. A second program constructs (q+1)/2 from two nested divisors of A+ε, removes impossible square residues, and computes the opposite divisor sum by trial division. The counts and SHA-256 over all complete survivor rows agree. The restrictions on A and e are integral to this computation.

The second calculation takes every odd A≤99, both signs, every prime exponent, all even excesses from 2 through 128 and the three positive controls 354, 546 and 1386. The linear exceptional branch above is omitted. The Python calculation uses the divisibility reductions. The C++ calculation directly evaluates the two divisor sums over the bounding intervals, including 207156 decompositions. At e=2 its maximum quadratic bound over the tested excesses is attained at an endpoint by convexity. They agree on all 12 matching decompositions, representing 4095, 5775 and 164835. Certificates show that each is semiperfect.

    python -BI search_neighbors.py 100001 primary-100001.json
    python -BI verify_neighbors.py primary-100001.json
    python -BI all_powers.py all-powers.json
    g++ -O2 -std=c++17 check_all_powers.cpp -o /tmp/e470-neighbors
    /tmp/e470-neighbors > direct-powers.txt
    python -BI compare_powers.py all-powers.json direct-powers.txt

The director derived the prime-power elimination, the squarefree semiprime obstruction and the all-excess finite search, and implemented both computational checks. Team Nonexistence independently checked the arguments and derived the uniform two-thirds bound. Team Existence independently reviewed the excess-two restrictions and developed complementary two-block and Pell searches. Dot's external review is pending. These results concern the square-neighbor family. The original existence question remains open.
