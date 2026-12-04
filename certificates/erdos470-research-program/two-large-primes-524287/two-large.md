# Both primes exceed 524287 when exactly two exceed 31

Let N be odd and weird. If exactly two distinct primes dividing N exceed 31, then both exceed 524287. The exponents, the total size and the remaining prime divisors up to 31 are unrestricted. Earlier verified reductions restricted the possible excess σ(N)−2N to 6, 10 or 18 in this branch. [Prior theorem and proof](../three-prime-and-quartic/two-exterior.md)

The literature scout completed the 480-cell partition using 451 cells through their individual ceilings, then cell 28 through 785384 and the last 28 through 524287. The director independently constructed exact geometric exponent boxes and searched the previously uncovered interval from 131072 to 524287 for the smaller exterior prime. Including a second exterior prime and both prime powers, the 293, 145 and 106 boxes at the three excesses respectively produced zero matches. Each row includes the cumulative number of hits. The traversals used different partitions, so their counts are reported separately. The independent traversal checked 956324 prime attachments across 313723662 panels.

    python -BI ranged_roots.py 6 10 18
    g++ -O3 -std=c++17 ranged_pair.cpp -lgmpxx -lgmp -o /tmp/erdos470-ranged
    for e in 6 10 18; do /tmp/erdos470-ranged even-input-$e.tsv $e 524287 /tmp/replayed-$e.txt; done

[Scout final cells](smooth-two-fringe-character-524287.txt) · [Scout cell 28](smooth-two-fringe-heavy-cell28.txt) · [Scout source](smooth-two-fringe-characters.cpp) · [Earlier 451 cells](../three-prime-and-quartic/smooth-two-fringe-heavy-cells29up.txt) · [Director E=6](e-524287-6.txt) · [E=10](e-524287-10.txt) · [E=18](e-524287-18.txt)

The odd weird number existence problem is open. Dot's separate referee review is pending.

## Replaying the scout's independent calculation

From this directory copy the [previously frozen input](../smooth-input/smooth-two-fringe-rows.txt) into the directory. Its SHA-256 is 83863bcbc3b5674e57d06852697d0924a552da4c3a41d0f7673b5693e207c18c. The mask 263232 selects excesses 6, 10 and 18. For the last 28 rows, run

    g++ -O3 -std=c++17 smooth-two-fringe-characters.cpp -lgmpxx -lgmp -o /tmp/check-outer-characters
    /tmp/check-outer-characters smooth-two-fringe-rows.txt 0 27 131072 524287 263232

The scout checked 406822 smaller-prime choices and 185337288 exponent nodes in this final portion. Rows 29 through 511 had already been searched to their individual ceilings with the original checker, and row 28 separately through 785384. The [character header](smooth-exterior-characters.hpp) and [original checker](../smooth-input/smooth-two-fringe.cpp) complete the replay sources.
