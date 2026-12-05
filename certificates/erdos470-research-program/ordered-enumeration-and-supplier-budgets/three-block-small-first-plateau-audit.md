# Audit of small-first three-block plateau search

Reran `hundredtenth/check-small-first-three-blocks.py` with its own exact integer and primality checks. It reports 61 fixed deletion cores, five eligible smallest fresh bases, 195 middle-prime cases before the deficiency filter, 121 deficient minimum pairs, 112 deficient double saturations, nine crossing pairs, maximum plateau start 6, maximum repeated-terminal exponent bound 2, 337 two-block prefix-exponent tests, 15086 bounded divisibility tests and no matches.

Coverage checked:

* The finite first and middle prime bounds come from saturating the remaining prime blocks. Prime, freshness, coprimality and deficient-prefix screens are necessary for exact equality. The first-base enumeration is inclusive up through 79.
* In each of the nine crossing pairs, direct integer checks establish that exponent at least two on p already makes Tp²q nondeficient. The surviving exponent-one branch is handed to the two-block inversion.
* For deficient double saturations, plateau edges partition into a<k and a≥k,b<k. The remaining interior has a,b≥k and terminal prime m−1 for singleton exponent or m for repeated exponent. The code checks m for primality and freshness before using strict saturation, and includes the boundary c=c₀, so the full-candidate edge is not inadvertently discarded.
* `two_fixed_bases` uses the exact bilinear factorization and the divisor-size bound, with both exponent lower bounds and the exact equation checked on every candidate. Its nonpositive saturation coefficient and zero-factor exclusions are valid. The one-variable inverse covers the finite pre-plateau and both terminal-exponent cases.
* The check is restricted to t coprime to 1155 and three fresh distinct bases outside the whole old base list. The separately checked restored-base slice can be combined only for weirdness, because restoring an old base to exponent ≥2 proves semiperfection rather than failure of equality. Other three-block first-base ranges and other initial cofactors remain open.

The 121-pair count and the nine crossing cases agree with the independently computed rational bounds in `three_block_small_first_caps.py`. This is an audit and independent rerun of the same implementation, not a second independent implementation of its full search.
