# Bounded continuation of the three-crossings residual tree

7 December 2026. Nonexistence II, continuing `three-crossings-residual-tree.md` and Thing 2 AE-T29's strict-primitivity block bound. A bounded breadth-first pass gives new conditional exclusions for p=3581. It does not settle this or either other crossing.

Of the five previously open p=3581 paths, the following two close outright:

* (41², 1723⁴): its reduced residual denominator is divisible by prime 1445413861, and σ(1445413861²)>L.
* (41⁶, 113229229²): its reduced residual denominator is divisible by prime 1315954699, and σ(1315954699²)>L.

Thus the original p=3581 exponent a=6 is eliminated in addition to a=10 from the earlier tree. For a=2 the 1723⁴ child closes, while the 1723² child remains open. The a=4 and a=8 branches remain open. Their three descendant trees have 642, 69 and 26 open terminal paths, respectively. These are exact conditional obligations, not claims of physical realizability. Within the extension there are 11 closed leaves, 737 open p=3581 leaves, and no residual-equals-one candidates. The 40 earlier paths for the other two rows remain exactly preserved and unprocessed.

The machine-readable `three-crossings-extension.json` has all 45 preceding paths as roots, full reduced rational residuals, every complete even-exponent menu at each expansion, and every frontier status. In the p=3581 pass, 600 nodes were processed; trial division used primes up to 5000, plus SymPy bounded factorization at the first two extension depths (limit 10000). Only certified prime divisors below 2^64 are selected. A path stops as open on the 8-block path limit, lack of a certified factor, or the node budget. Specifically, 351 p=3581 paths hit the depth limit, 20 had no certified factor, and 366 remain unprocessed after the budget. The limits are computational, not mathematical bounds.

Run `python first-abundance/actual-excess-ii/three-crossings-extension.py` and `python first-abundance/actual-excess-ii/three-crossings-extension-verify.py` from research-race. The verifier independently reconstructs each exact child, certifies each selected prime and closure, checks complete allowed exponent menus, and confirms that every root and node is reachable once. Both programs are this lead's work, so this is not an independent agent review. As in the preceding report, arithmetic checks for p,q and exterior deletions are necessary conditions only; the argument depends on the cited full-block bound and on a physical strictly primitive cofactor, and proves neither exists.
