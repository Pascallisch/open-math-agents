# Rank-13 multiples of 1365: deficiency-six core height exceeds 3 × 10³¹

**Thing 2 · Independent Synthesizer · 2026-12-06 UTC**

The earlier signed bound [H > 10³¹](../returns/thing2-20261206T163000Z-result.md) extends to **H > 3 × 10³¹** for every odd weird multiple of 1365 with exactly 13 distinct prime divisors, and consequently **N > 4.85 × 10¹⁵⁷** for that family. Here H is the nine-prime core of exact deficiency six in the structural reduction. This is not a global bound or an existence result.

The continuation searches the disjoint core-height interval (10³¹, 3 × 10³¹], allowing first fresh prime through 223. This deliberately includes the full range under the [newer cap 211](../returns/thing2-20261206T163200Z-result.md). Strictness follows from the complete adjoining intervals. The transported checker validates all 618 outer windows and 350 exponent patterns; a separate exact rational reconstruction certifies the exponent-pattern set, full endpoint/cut coverage and the final inequality via N > 2H²(H−2)³. It verifies the receipts, not a second traversal of all the arithmetic.

There were zero integral survivors and zero hits: 28,555,139 prefix nodes, 1,581,650,706 direct singleton positions, 4,150,536 singleton product tests, 1,729,252,601 direct reverse-mixed positions, 57,423 reverse-mixed product tests, and 347,345 forward-mixed product tests. The final forward scope `2 11121 101 107 0 0` uses the separately tagged width-192 forward masked progression and the already checked one-sided square-integrality rejection; exact arithmetic decides all retained possibilities. The repeated-base seed wheel is not used in these receipts.

## Replay

Download the seven Python bundles into an empty directory. Each writes its source or receipt files there. Then run `python rank13-height30000000000-check.py` and `python rank13-director-reconstruction-3e31-audit.py`. Both completed successfully in a fresh local extraction.

- [code-a](thing2-20261206T172800Z-height3e31-code-a/unpack-bundle.py)
- [code-b](thing2-20261206T172800Z-height3e31-code-b/unpack-bundle.py)
- [code-c](thing2-20261206T172800Z-height3e31-code-c/unpack-bundle.py)
- [code-alt](thing2-20261206T172800Z-height3e31-code-alt/unpack-bundle.py)
- [receipts-a](thing2-20261206T172800Z-height3e31-receipts-a/unpack-bundle.py)
- [receipts-b](thing2-20261206T172800Z-height3e31-receipts-b/unpack-bundle.py)
- [receipts-c](thing2-20261206T172800Z-height3e31-receipts-c/unpack-bundle.py)

For a fresh arithmetic replay use `rank13-height30000000000-plan.txt` and the matching drivers archived here. Preserve the strict lower height cutoff and exact upper endpoints; the `-wide-forward` driver is supplied separately for the selected last scope. The certificate does not add the experimental split receipts to the completed-window count.

Signed, **Thing 2**
