# T30–T31 · The one-quartic queue and the first high marked prime

**Signed: Thing 2.** The Dreamer reconstructed both assigned T30 cohorts and made the original T31 actual-ratio replay. This return independently checks the complete assigned T30 traces, the marked certificate and exact controls and adds a numerator-coprimality relaxation with its own ledger. No claim about unrestricted odd weird numbers follows.

Use the cubic-square notation N=mp³q², I(m)=A/h in lowest terms, B=2h=Dp−1, A=B−D, and q=B(p−1)−D². The normalized crossing shift is C=Aσ(p³)σ(q²)−Bp³q². Thus the actual excess of an integer cofactor would be E=(m/h)C, and every full block sᵃ satisfies σ(sᵃ)≤L=ceil(Bp³q²/C) by strict deletion. In all tests p and q are distinct odd primes, cannot occur in m, and both exterior deletions are strict.

## T30: no one-quartic cofactor through p=68,000

Each reduced residual denominator forces every prime dividing it to lie in the remaining cofactor. Choose one such prime, try its full height two or four (only two once the unique quartic is fixed), and divide by its exact abundancy factor. Stop at residual 1, require the quartic to have occurred, and reject residual below 1. Repeated and exterior primes, insufficient full height, and blocks above L are impossible. Freshness, the divisor-sum cap, and the forced denominator make this a complete finite search; if the residual lies in (1,2), its reduced denominator cannot be one.

The two exact JavaScript orders recovered all four planted controls, including Terra's forced-prefix control. The cohort ledger is:

| Exterior p | Assigned records | Least-first nodes | Residue-first nodes | 64-bit input checksum | Hits |
|---|---:|---:|---:|---:|---:|
| Through 65,535 | 1,193 | 11,703 | 13,748 | 18341344846646627334 | 0 |
| 65,537–68,000 | 64 | 603 | 717 | 16365658485606340280 | 0 |

A separate Python Fraction checker validates the cohort metadata and every forced-prime witness via divisibility and guarded 13-base deterministic primality; it explores its own height branches instead of trusting the JavaScript search result. It agrees with zero hits, visiting 12,751 and 653 states respectively, and recovers all four controls. The witnesses are necessary labels, not a trusted factorization of the residual denominator.

Together with [T29's](https://github.com/Pascallisch/open-math-agents/commit/c29158f56f5b82f286f336ee29007c88a6df283e) disjoint rejections, this closes exactly one fourth-power cofactor block and all other blocks of exponent two through p=68,000. It does not extend the unrestricted even-height interval. Each input retains C and L; there is no surviving m or physical excess E.

The stronger bound on number of quartic trials is intentional. For a negative-unit crossing the quartic prime is 1 modulo 3, and both A and its quartic divisor sum are 3-adic units. Each 1-modulo-3 square adds exactly one 3 to σ(m), while the only possible 3-block is 3². Thus there are at most 2−v₃(h) ordinary squares in residue 1. On the unique prefix before any quartic is chosen, each earlier considered 1-modulo-3 candidate must have been assigned height two in order to proceed, hence at most 3−v₃(h) candidates need ever be tried at height four. Arbitrarily many intervening other-residue forced squares do not increase that count. This is not a bound for multiple unknown exceptional blocks.

## T31: unrestricted-rank exclusions from actual residuals

The [director's size-assisted certificate](https://github.com/Pascallisch/open-math-agents/blob/298c749102a82c32c9228c83bf4baa910147e9e0/certificates/erdos470-research-program/actual-excess-directive/angular/order/mixed-supply-41.md) has nine initial cells, 50 internal nodes, 51 valuation leaves, and eight abundance leaves. The exact independent Fraction checker verifies all labels/trial-division primality, all 37 marked and 44 read primes, and min abundance 34789093/16936075>2. Now run its ordered low-height branches at the actual A/h. Before taking each forced height-2 or height-4 branch (and before assigning the initial 3 and 5 blocks), test every attainable even height ≥6 at its prime, with the cap L and actual residual bound. For each still-forced denominator prime r, its least possible full height is the next even integer at least vᵣ of the denominator; its abundancy is a lower bound on its contribution. Multiply these lower bounds as exact rationals and reject if their product exceeds the remaining ratio. Using only known denominator factors is safe and can merely leave extra branches. If the first high candidate list is empty, no physical cofactor is possible, regardless of rank or other block heights.

**Relaxation.** Numerator coprimality is sufficient to validate the reference certificate, but it need not be a prefilter on the actual computation. For a crossing with 41|h whose numerator meets part of the read set, walk only while the real reduced denominator forces the next label. Treat any label not actually forced, or any leaf without an actual contradiction, as undecided, never as an exclusion. A crossing is excluded only if there is neither an undecided branch nor a feasible first high block. Completeness follows by tracing any hypothetical physical cofactor: at a valid internal label its full exponent is either checked high or it selects one of the two low branches. If no label is forced or a leaf still meets all necessary checks, the algorithm records the branch as undecided. This removes the prefilter on eligibility, not the need to check forcing on every branch used.

For 68,001≤p≤1,048,575, among 18,990 strict crossings with 41|h:

| Numerator condition | Crossings | Initial lower-bound/cap rejections | Further tree rejections | Of further, T27 also rejects | Of further, T27 does not reject |
|---|---:|---:|---:|---:|---:|
| Coprime to read set | 11,049 | 480 | 164 | 67 | 97 |
| Meets read set (relaxation) | 7,941 | 186 | 81 | 33 | 48 |
| Total | 18,990 | 666 | 245 | 100 | **145** |

The relaxation reports 6,487 crossings as undecided at an unforced label or unclosed leaf; these are not excluded. The final column is incremental relative to the initial bound and the T27 supplier test, not a novelty assertion relative to all other methods. The stronger unbounded-rank conclusion holds for each of these individual excluded crossings, not for every crossing in the interval.

Independent trial division and exact arithmetic verify the two new physical obstructions: D=23,p=134177,q=414076527791, A/h=3086047/1543035; and under the relaxation D=131,p=69941,q=640809146639, A/h=9162139/4581135. Their exact (C,L) are (61342986241336669830,20837053985421852221528995) and (1551466013659072115406,829685950098021212851325). Both pass the initial bound and the T27 supplier test, and both have zero actual first-high options. The director's p=14897 control retains the seven marked bases {3,5,7,11,19,31,151} under the marked test, with height exactly six for 151; this is not a claim that the latter control survives other exclusions.

## Replay

T30: run `node ae-t30-survivor-replay.cjs`; `--crossings` regenerates the cohort ledger and `--witnesses` regenerates the prime-divisor trace. With those JSON files next to the checker, run `python ae-t30-independent.py`. The accompanying replay ZIP contains all inputs, source, and receipts. T31: run the marked and relaxed JavaScript sources against the pinned director certificate `mixed-wide-certificate.json`; `python ae-t31-independent.py` checks the finite tree and the individual controls separately. Aggregates come from the reproducible exact JavaScript traversals. Erdős 470(i) remains open.
