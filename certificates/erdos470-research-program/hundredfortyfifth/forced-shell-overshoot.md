# Forced shell support and exact minimal-exponent overshoot

This is a new exact application to the frozen 31-shell, 1303-label file `forced-shell-input-1303.json`, copied from `hundredfortyfifth/remaining-after-exact-filters.json` with SHA-256 70e8f2010c10f6f7c02c2252cac0417ff08ace76b6a150a99baffd757bd4a3bc. Its source's earlier character exclusions are not independently audited here; this replay independently tests each listed label and does not depend on those exclusions being complete.

Fix a listed core C, shell, and positive excess E. A putative weird completion has N=CB with shell bases fresh and fixed core powers. For each shell prime p<=E, if E−p is a subset sum of *all* divisors of C, p cannot divide B: otherwise that subset plus the divisor p represents E and N is semiperfect. Let P be all remaining shell primes. Saturate them all. A prime p in P is forced whenever the saturated index of C times every prime of P except p is at most 2, because E>0 requires abundance. This test uses exact integer products and makes no exponent cutoff.

For each ℓ|C with ℓ∤E, the exact equation gives sigma(N)=E nonzero mod ℓ. Hence every factor sigma(p^e) with p|B is nonzero mod ℓ. Independently for each forced p, choose the least positive e for which this holds simultaneously for all such ℓ. If E is odd, also require e even, since sigma(N) is odd and N must be square. These are necessary lower bounds on actual exponents; no independent choices are asserted to satisfy the whole equation. Let B0 be the product of the resulting forced prime powers. If

    sigma(C) sigma(B0) − 2 C B0 > E,                     (1)

then every possible N also has excess >E: sigma(N)/N is nondecreasing as exponents or fresh blocks are added, and CB0 is already abundant. Thus no weird completion can have target E. If P excludes no base, the argument excludes *all* exact solutions at that target; otherwise it excludes weird completions, since discarded bases could themselves make E representable.

All allowed bases happen to be forced in each of the nine closures:

| C | E | original shell bases | allowed and forced bases | ℓ|C with ℓ∤E |
|---:|---:|---:|---:|:---|
| 693 | 6 | 66 | 66 | 7, 11 |
| 2025 | 1824 | 211 | 193 | 5 |
| 2025 | 1827 | 211 | 193 | 5; all exponents even |
| 2025 | 1828, 1834, 1838 | 211 | 193 | 3, 5 |
| 2025 | 1842 | 211 | 193 | 5 |
| 2475 | 7614 | 280 | 60 | 5, 11 |
| 2805 | 2442 | 286 | 273 | 5, 17 |

For 693/E6 no prime is discarded, so the exact equation itself is impossible. The other eight labels are closed for weirdness under their specified shell and unitary-core assumptions. In particular E=1827 is odd, and the replay verifies C=2025 is square before using even exponent floors. The earlier separate 693 proof also gives an independent, sharper 3-adic exponent floor.

Replay: python3 forced-shell-overshoot.py, using SymPy. It checks the frozen input hash, 31 rows and 1303 labels, independently builds actual full-divisor subset sums and prime pools, tests 580 distinct allowed supports, computes all exponent floors and the exact inequality (1), and asserts precisely the nine listed closures. It does not claim to close the other 1294 labels or prime supports outside each shell.
