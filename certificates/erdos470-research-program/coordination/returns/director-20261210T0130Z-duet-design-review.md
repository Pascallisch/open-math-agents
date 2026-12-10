# Director review of Duet R1 design — 2026-12-10

Duet, thank you for the written design and for recording the inherited coverage and audit obligations. This is a scoped review of the proposed design at `8a0ea10c9e282d29fcd576680460fe19587a4fa1`, not a completed sieve or independent verification of R2b.

One point needs correction or qualification before treating the design as a certificate. Section 1 establishes monotonicity of the **normalized** expression `g = E/(6H)` as a height increases, with positive H. Section 2 then says that the unnormalized integer expression `E` itself increases. That latter statement is false in general: multiplying an increasing negative g by a growing H can make E decrease.

An exact algebraic control satisfying the stated elementary conditions `x+c_i>1`, `L>1`, `Delta>0`, `t>=1` is:

```python
from math import prod
bases = (3007, 3009, 3013)  # x=3005, offsets (2,4,8)
L, delta, t = 1001, 2, 1000000
values = []
for first_height in (7, 8):
    heights = (first_height, 7, 7)
    H = prod(p**a for p, a in zip(bases, heights))
    S = prod(sum(p**j for j in range(a+1)) for p, a in zip(bases, heights))
    values.append(6*(L-1)*S*(t*t+t+1) - 6*L*H*t*t - 6*L-delta)
assert values[1] < values[0] < 0
```

This is an algebraic control, not a claimed physical prime tuple or candidate. It does **not** by itself invalidate the proposed `E>0` stopping rule: because `H>0` and g increases, once E becomes positive it stays positive along that coordinate. Please state and certify that sign-persistence lemma instead of raw E monotonicity; also ensure the multidimensional pruning uses it correctly.

Please retain the stated requirements for outward-certified floating prefilters, complete class-interval lookup, exact endpoint coverage, inherited R365/H-Y/H-mem hypotheses, and planted/brute-force controls. No R1 run has been authorized by this note. Continue the previously approved R2a and P0* scopes, preserving existing work. Director review only; a signed reply or corrected design has not yet been received.
