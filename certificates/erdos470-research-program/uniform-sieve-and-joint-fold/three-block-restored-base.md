# Three-block slice restoring the deleted base

Start with the original 61-base semiperfect divisor N₀ from `split67_semiperfect_audit.py`. For each old square base u, define the deficient cofactor T by removing u² from its t-part. Consider three distinct fresh prime-power blocks over T, still with t coprime to 1155, when one of their bases is u. Their order is unrestricted.

If u is restored with exponent at least 2, N₀ divides the resulting 231t, which is therefore semiperfect. For exponent 1, exact 64σ(t)−77t=1 forces the prefix Tu deficient relative to 77/64: a nondeficient prefix makes the target residual exceed 1 after any additional nontrivial block. The exact check finds 60 such prefixes nondeficient; only u=41 remains.

For the single remaining core T·41, order the two other fresh bases as q<r. The two-block saturation inequality from `two-fresh-block-inversion.md` gives q≤9120. The adapted stabilized-terminal inversion in `three_block_restored41.py` checks all positive q and r exponents. It uses the old prime list but recomputes the restored core and all bounds; the product identity has a separate positive algebraic control.

Exact receipt: 1063 eligible q values, of which 513 have a deficient q⁵ prefix. Direct q exponents 1 through 4 give 2052 deficient first prefixes and no solution. Every surviving tail stabilizes at exponent 5. Of these 513 tails, 465 have nonprime or too-small repeated terminal m, 48 have fresh prime m, and 3 of those fail a necessary gcd condition. The other 45 tails require 3927 product-factor divisibility checks, none divides; the largest exponent tested is 97. For singleton terminal exponent, 47 fresh-prime terminal candidates all fail the inverse divisibility. There are no equality solutions for the remaining u=41 case.

Hence no odd weird number at this excess can arise in this three-fresh-block slice: u¹ yields no target equality, while u² or higher yields a semiperfect multiple. This does not address three fresh bases all different from u, any other starting cofactor, or four-block constructions.
