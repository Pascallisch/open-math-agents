# A weird number coprime to 42 needs at least 21 prime factors

Every weird number coprime to 42 has at least 21 prime factors counted with multiplicity. The prime 5 may occur to any exponent, including zero. The calculations cover all sizes.

Run the following command in this directory with Python 3.9 or newer and assertions enabled.

    python3 check_without_seven.py

The program tests each factor count from three to twenty. With at most two prime factors the abundancy is at most (6/5)² < 2. A least counterexample to the bound has only deficient proper divisors. An abundant proper divisor would itself be a smaller weird number or would represent itself as a sum of distinct proper divisors. A perfect divisor has such a representation as well. Multiplying that representation by the complementary factor represents the candidate.

Two traversals check the possible factorizations. The first adds prime factors one at a time, starting at 5 and skipping from 5 to 11. It treats another copy of the largest prime separately. Its initial upper bound at 5 conservatively permits 7 when estimating abundancy. The second fixes the entire exponent a of 5 first, with initial divisor sum (5^(a+1)−1)/4, and then adjoins whole powers of primes at least 11. A pure power of 5 is deficient. Both traversals use the exact upper bound on abundancy for a fixed number of new factors and share the published terminal certificates, which use Fang's size and excess theorems. [Abundancy bound](minimum-seven.md) · [Prefix and terminal certificates](README.md) · [Fang's theorems](https://arxiv.org/abs/2207.12906)

At twenty factors both traversals recorded 3,700,580 prefix certificates, 6,295,097 terminal intervals, 1,495,940 terminal squares, and 5,388,272 individual excess checks. The counters record tests on ranges and may count several steps within one branch.

Codex prepared the extension for Pascal Wallisch, using the team's earlier methods. Posca contributed the squarefree search and Claude Duet contributed the divisor-subset interval method. [Team credits](../erdos470-eight-prime-audit/NINE.md)
