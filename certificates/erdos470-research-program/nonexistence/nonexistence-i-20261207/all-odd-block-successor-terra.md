# All odd-height successors at one actual excess

Terra Nonexistence I, 7 December 2026. This continues `odd-block-excess-paired-rows-terra.md` and uses the same physical prime-power rows. The simultaneous lcm statement is rank- and height-free. The counterexamples are actual odd abundant integers, not odd weird numbers; they rule out a proposed forcing step from abundance, exact excess and odd-height data alone. Independent review pending.

Let N be odd and abundant, E=σ(N)−2N>0, and let B be its odd-height prime bases. An odd divisor sum is equivalent to a square input, so B is nonempty exactly when E is even. If B is nonempty, set

    L=lcm_{p∈B}(p+1).

Each p+1 divides the corresponding geometric block, hence L|σ(N). For the **same actual** E,

    E≡−2N (mod L),       gcd(L,E)=2 gcd(L/2,N).          (1)

The second identity is exact, including all common prime powers; L is even. Consequently gcd(L,E) has exactly one factor 2 and gcd(L/2,N)|gcd(N,E). For each p, this specializes to the single-block identity in the preceding note. It is stronger bookkeeping than multiplying the per-prime gcds: common successor factors are retained only to their correct lcm valuation.

For an odd weird N, a given block p is usable by the paired-row criterion only if p+1|E; equation (1) then forces (p+1)/2|gcd(N,E), and the physical coefficient target must be missed. The lcm congruence does not force any block to be usable. Indeed if **all odd-height bases are 3 mod4**, then L is a multiple of 4, so σ(N)≡0 mod4 while 2N≡2 mod4. Therefore E≡2 mod4, and no p+1 divides E. This works with any number of such bases and arbitrary even-height blocks. It is not a contradiction to odd weirdness, because an odd weird input with this pattern is not known to exist or be impossible.

## Physical countercontrols

N=1575=3²·5²·7 is strictly primitive abundant, as its maximal deletions 525,315,225 have divisor sums 992,624,403. Its true E=74, its only odd-height base is 7, and 8∤74. It is semiperfect: 74=5+9+15+45. Thus strict primitivity and actual abundance do not force a usable odd-height block.

N₀=5775=3·5²·7·11 is odd abundant, σ(N₀)=11904, and E₀=354. Its three odd-height bases are all 3 mod4, so none of 4,8,12 divides 354. It is semiperfect, witnessed by the distinct proper divisors

    354=7+11+15+21+25+33+35+55+75+77.

For any finite set of fresh primes p≡3 mod4, put N=N₀∏p. Infinitely many such primes exist. Each N is odd abundant, all its odd-height bases are 3 mod4, and its actual E is 2 mod4; hence no odd-height successor divides E. Both the total rank and the number of odd-height bases can be made arbitrarily large. Every such N is also semiperfect, by scaling the proper-divisor witness of N₀ by N/N₀. The family is not claimed strictly primitive, and it does not supply an odd weird counterexample.

A stronger square scope control supplied by the director is N=342225=3⁴·5²·13², with σ(N)=686433 and E=1983. Its maximal deletion deficiencies at 3,5,13 are 1230,4032,136, so it is strictly primitive abundant and has no odd-height blocks. The distinct proper divisors 5,9,15,25,27,39,45,65,75,81,117,135,169,195,225,351,405 sum to 1983, proving it semiperfect. The arithmetic has been independently checked; it is not a weird candidate. Therefore any proof that every odd weird N has a usable odd-height block needs a genuinely weird-specific input beyond oddness, abundance and (1), or must address square N separately. No such input or unbounded-rank nonexistence proof is established here.
