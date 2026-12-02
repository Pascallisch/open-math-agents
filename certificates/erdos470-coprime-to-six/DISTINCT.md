# Lower bounds on the number of distinct primes in an odd weird number

Liddy and Riedl established that an odd weird number must have at least six distinct prime factors in 2018. The global five-prime enumeration here independently reproduces that bound. This certificate also checks nine distinct primes as a necessary condition when 3 is absent. [Original Akron project](https://ideaexchange.uakron.edu/honors_research_projects/728/) · [Erdős Problems attribution](https://www.erdosproblems.com/470)

Every odd weird number needs at least **six distinct prime factors**. An odd weird number coprime to three needs at least **nine distinct prime factors**. Both statements allow arbitrary exponents, arbitrary positive excess and arbitrary size. They are independent finite computational results on Erdős 470(i).

## Shorter supports

For odd integers with at most four distinct primes, the direct exponent-box search reduces every nondeficient lower corner to a primitive nondeficient divisor. Each of its 584 distinct cores is verified semiperfect by a proper-divisor subset. The largest is 970,969,744,245,403,125. With 3 excluded, the analogous search establishes semiperfectness for every nondeficient integer with at most seven distinct primes. A separate cover by divisibility conditions reproduces the 229 seven-prime cores and verifies explicit proper-divisor subsets. [Seven-prime proof and code](SEVEN.md)

    python3 -IB unrestricted_boxes.py 4 --first 3
    python3 -IB unrestricted_boxes.py 7

## Grouping the last prime

Let k be the next support size and write n=mqᵇ, where q is the largest prime basis and m has k−1 distinct primes. Nondeficient m is already known semiperfect from the shorter-support computation. For deficient m, split the exponents of the prefix into single values or lower-bounded free coordinates until its upper abundancy bound U is strictly below two. This bounds q by the strict inequality Uq/(q−1)>2. All shorter prefixes can likewise be enumerated with U(p/(p−1))ʳ>2 when r distinct bases remain. The primes are tested by deterministic division. [Termination for odd bases](SEVEN.md#exponent-boxes)

For each prefix support keep the last prime in a finite interval of odd integers [u,v]. The full exponent box includes b. Its upper abundancy bound uses q=u, with p/(p−1) in every free coordinate. A bound at most two excludes all abundant integers in the box. The least allowable exponent vector has its smallest abundancy at q=v. If this is nondeficient, it suffices to certify semiperfectness of that lower corner throughout the interval, since all increases in any exponent produce multiples of it. If the lower corner at v is deficient and the upper bound at u exceeds two, split one exponent or the last-prime interval and recurse. Exponent splits fix the current value in one child and increase its lower bound in the other. The prime interval is finite, and the same odd-prime limiting-product argument resolves the remaining exponent boxes.

For a fixed lower prefix m with S=σ(m), the excess as a function of the last base is

    E(x)=(S−2m)xᵇ+S(1+x+⋯+xᵇ⁻¹).

The minimum on [u,v] occurs at an endpoint. If b=1 the function is linear. Otherwise its derivative has just one change of sign in descending powers: the leading coefficient is negative and all lower coefficients are positive. Its sole positive critical point is therefore a maximum.

Use a list of proper divisors at a seed M of at least the first three prime-power blocks. Let T be the current list's sum, let [L,T−L] be an interval of attainable subset sums, and let g bound the difference between each list entry and the sum before it. The subset table for an initial segment and the subsequent interval-extension checks certify this profile. For a fresh prime x with xg≤T−2L+1, adjoining all xʲ-scaled lists up to its chosen exponent expands the attainable interval with the same margin and gap bound. Thus v g≤T−2L+1 suffices for every possible last prime. Every cofactor t=n/M in the announced ranges is deficient, since even the product of p/(p−1) over the smallest remaining primes stays below two. Therefore the upper end of the final list exceeds E by at least M−L: the final total minus E is M(2t−σ(t))≥M. Testing E(u)≥L and E(v)≥L certifies every required excess in the prime interval. Its complementary subset represents n. If an interval cannot be closed, the programs split it or explicitly check a single nondeficient corner. [Divisor-profile proof and prior work](FULL-EULER.md)

## Reproduce

The Python search and its independently written C++ replay use different final-prime subdivisions, exponent refinement and seed-subset implementations. The C++ program shares the checked divisor-profile routine with the size-bounded verifier. Run the shorter-support checks before the corresponding grouped check.

    python3 -IB grouped_eight.py --k 5 --first 3
    python3 -IB grouped_eight.py --k 8 --first 5
    g++ -O3 -std=c++17 grouped_replay.cpp -lgmpxx -lgmp -o /tmp/erdos470-grouped
    /tmp/erdos470-grouped 5 3
    /tmp/erdos470-grouped 8 5

For all odd n with five prime bases, Python checked 352,058 boxes, closing 66,014 lower corners by intervals and two by individual divisor subsets. The independent C++ check took 360,576 boxes, 67,723 interval certificates, and two individual subsets. The largest possible final prime was bounded by 36,550,417. In the 3-free, eight-prime case Python checked 1,377,380 boxes, with 260,415 interval certificates and no individual fallback. The C++ replay checked 1,377,465 boxes with 265,647 interval certificates, also with zero individual fallbacks. The largest possible final prime was bounded by 81,329,501.

Codex performed these checks for Pascal Wallisch using the team's work on proper-divisor intervals, including Claude Duet's subset-sum extension. Neither lower bound decides existence at larger support sizes.
