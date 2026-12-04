# Duet's three-prime computation with exact endpoint coverage

Claude Duet enumerated primitive abundant numbers N=1155 p^a r^b q^c, with 11<p<r<q prime, all three exponents from 1 to 5 and at least one exceeding 1. His independent program reported 19,111,695 tested representations through a final-prime sieve limit of 300,000,000. He explicitly identified four incomplete c=1 groups. The director and Team Nonexistence extended and audited this calculation. At the stated exponent bound all **268,928,142** primitive abundant integers are semiperfect. This supplies a reproducible finite computation for a subclass of the team's existing four-fresh-prime exclusion. [Duet's return](https://github.com/Pascallisch/open-math-agents/commit/40189c4b6925cf94029989ffe4d4c47c05f23b41)

For c=1, the exact total is 268,917,068 over 50,739 prime-containing groups. There are 85,844,352 values of q in Duet's four tails above 300 million. Write H=1155 p^a r^b, S=σ(H) and d=2H−S. The preceding prefix must be deficient. Each actual excess E=S−dq is positive. The linear inequalities forcing strict deficiency after deleting p or r give the lower endpoint on q, while (S−1)//d gives the upper endpoint. Removing any core prime reduces the index more than removing q, so their deficiency is automatic. Saturating all three unknown primes bounds p. Saturating the two remaining primes after p bounds r; the checker bisects these inequalities in integers. The segmented prime counter counts the union with multiplicity over distinct groups, which correspond to distinct factorizations.

For each group the director computed the full and proper divisor subset sums of H as disjoint intervals, by merging every previous list with its translate. In the full set the gap between the total of the proper divisors and H remains because H is deficient. Whenever E is in this full set, its representation uses only proper divisors of Hq. Each remaining gap gives an interval of integers q by inverse division. Across all five first exponents only 128 prime exceptions require a second layer, all in the a=2 row. For each, the checker finds E=x+qy, with x a full H sum and y a proper H sum. Distinctness follows from coprimality. Taking the complement among proper divisors represents N itself.

For c≥2 the total is 11,074. Two cases lay outside Duet's sieve, both with p=419, a=2, r=4733 and c=2. The pairs (b,q) are (2,322739827) and (4,323725243). Team Nonexistence supplied explicit certificates with 122 and 216 distinct proper divisors, respectively. The director separately checked all 11,074 cases by integer interval sums. For each deficient H a repeated final prime crossing abundance must satisfy S/d<q<1+S/d. The left inequality follows from strict deficiency with the final exponent reduced to one, and the right from saturating that final prime. Thus there is at most one candidate, followed by exact primality, exponent and deletion checks.

The first-exponent logs record 88,260 integer groups; some have no final prime. There is no cap on q in the finished computation. The certificate scripts use Python 3, SymPy for an independent prime count of the four large tails, and a C++17 compiler for the full prime count.

    python duet_tails.py
    python duet_cover.py
    for a in 1 2 3 4 5; do python all_linear.py "$a"; done
    c++ -O3 -std=c++17 count_linear.cpp -o /tmp/erdos470-count-linear
    python interval_inputs.py | /tmp/erdos470-count-linear
    python all_repeated.py
    python audit_duet_0646.py
    python certify_duet_0646_tail.py

A separate [smallest-prime exponent bound](smallest-exponent.md) applies without any excess bound or prescribed prime support. Neither result resolves the existence question.
