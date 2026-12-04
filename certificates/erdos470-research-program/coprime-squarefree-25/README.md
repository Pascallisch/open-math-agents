# A necessary prime divisibility relation through 25 distinct factors

Let σ(n) denote the sum of all positive divisors, s(n)=σ(n)−n, and E=σ(n)−2n. An odd squarefree abundant n with at most 25 prime factors and gcd(n,σ(n))=1 is semiperfect. Consequently, if an odd squarefree weird number has at most 25 prime factors, some two of its prime divisors p<q satisfy p | (q+1). This follows from σ(n)=∏(q+1). The result allows every positive E and every size of prime.

## Proof by prime prefixes

Coprimality requires each new prime q to satisfy gcd(q+1,h)=1 for the preceding prefix h. The product of the t greatest possible factors (1+1/q) is bounded above by taking the t smallest remaining primes compatible with h. Ignoring conflicts among those t can only enlarge the bound. As the next prime increases the bound decreases. Once this upper bound on σ(n)/n falls to two, every later branch is deficient or perfect. The base proof in check_rank22.py covers every prefix through rank 21 with 12 strict integer inequalities. For larger ranks we can stop at any earlier abundant prefix by induction. Scaling its proper representation by the remaining cofactor gives a proper representation of n. A squarefree odd integer with two or more primes cannot be perfect because 4 divides σ(n) and 4 does not divide 2n.

At a deficient penultimate prefix h write D=2h−σ(h)>0. A final odd q must satisfy q≤floor((σ(h)−1)/D) for E>0. Endpoints.cpp enumerates all possible prefixes and keeps every nonempty interval of odd q, including intervals without an eligible prime. The files endpoints-k.txt give the number of intervals and rigorous componentwise upper and lower bounds at each position. At ranks 22 through 25 the interval counts are 2, 377, 40221 and 15234931. Every such prefix starts with 5,7,11,17,23,31,37. Direct integer minimization at the upper odd endpoint proves E≥28 in every interval. The theorem requires no terminal primality decision.

For H=5·7·11·17·23·31·37, the subset sums of its 127 proper divisors include the entire interval [28,129916039], with s(H)=129916067. The program center.py verifies this with an exact bitset. More generally, suppose the proper subset sums of h contain [g,S−g], where S=s(h). Their largest distance between consecutive values is at most g because 0 and S are attainable. For a fresh prime p, every attainable sum b gives the interval [pb+g,pb+S−g] by adding the original and scaled layers of proper divisors. These intervals join if pg≤S−2g+1. Adding the still unused divisor h gives the larger interval [g,s(hp)−g] provided h≤(p+1)S−2g+1. The two layers are disjoint since p is fresh. For these prefixes h≤5S because h/5 is proper. The lower bounds on p and S suffice for this second inequality. Starting at H and g=28, center.py checks both inequalities at each step using the recorded position bounds. The narrowest slack in the first is 129914696. Hence E belongs to the final interval since E≥28 and s(n)−E=n≥28. The complement of a proper-divisor subset summing to E sums to n.

## Independent reproduction

Team Nonexistence's second proof treats the last two factors together. Across 200535 possible 23-prime prefixes h it bounds the product pq below σ(h)/2 and determines its residue modulo σ(h)/2 for each remaining small gap. The only small excesses requiring this test are 2 and 26. Neither gives a feasible residue. The large-excess case follows from the interval lift. See [the team's derivation](team-check.md) and [the recorded two-factor calculation](rank25-project.txt).

Run the following commands from this directory on 64-bit Linux with GMP development headers and Python 3. The four endpoint outputs are included for direct comparison. The prefix sieve upper limit is guarded by assertions at every requested successor. The optional minimum over genuine prime terminals uses GMP to discard proven composites. A probable prime can only lower the computed bound, and center.py verifies each attaining prime by exhaustive trial division. This extra minimum is unnecessary for the semiperfectness conclusion.

```sh
g++ -O3 -std=c++17 endpoints.cpp -lgmpxx -lgmp -o /tmp/e470-coprime-endpoints
for k in 22 23 24 25; do
    /tmp/e470-coprime-endpoints "$k" > "/tmp/e470-coprime-$k.txt"
    diff -u "endpoints-$k.txt" "/tmp/e470-coprime-$k.txt" || exit 1
done
python3 -BI center.py
python3 -BI check_rank22.py
python3 -BI check_blind_001.py
python3 -B check_rank25_project.py
```

The independent theorist supplied the blind exact-excess-two search. Team Nonexistence extended it to arbitrary positive excess and verified rank 25 with the two-factor argument. The director implemented the separate single-terminal traversal and bitset verification. The subset-sum lift builds on the team's prior divisor-interval work, including Claude Duet's. Dot's external adversarial review of this extension is pending. Repeated prime factors, larger coprime supports, and supports with a prime dividing a successor remain open under this argument.
