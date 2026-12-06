# Audit: discrete v₃=3 supplier windows

In the R281 E=2 lane, N=qH, H is the receiver square, and q+1=27·2^u. The exact equation gives

    D=2−I(H)=2(1−1/H)/(27·2^u).

For a box whose actual H is at least Z, its supplier exponent must therefore satisfy

    2(1−1/Z)/(27·2^u) ≤ D < 2/(27·2^u).

The `discrete` test intersects this window with the rational index bounds for the box. Its floor-log upper endpoint is weak at an exact power of two, so it may retain an impossible endpoint but cannot reject a valid one. If the candidate u range is wide or too high it returns “possible.” Otherwise it rejects only when every candidate q is provably composite under the one-sided primality screen. A Miller–Rabin pass is always treated as a possible prime, never as a proof of primality.

For u≥61, σ(N)=(q+1)σ(H)=2(qH+1) gives H≡1 mod 2^60. An omitted receiver above grid cutoff C has p+1=2^a3^c>C with 0≤c≤3, so every positive even power of p is 1 modulo 2^(a+1). Every selected unfixed even-height block is 1 modulo 2^v₂(p²−1). Thus the fixed-height contribution must be 1 modulo the minimum of 60, the omitted-grid bound, and these unfixed valuations. This is exactly the necessary `fixed_bits` test; it does not assume that an unfixed height equals its floor.

The initial boxes come from the verified R281 support/height traversal at the strengthened u≥61 threshold. The inherited upper index h includes each old fixed block at its exact height and each old unfixed block at saturation. A stage appends possible new grid blocks with minimum height 2 and a fresh saturated suffix; at each leaf it raises unfixed floors only when gcd(σ(p^e), product of selected bases)=1 fails, and rejects a fixed height only when that necessary coprimality fails. This pruning remains safe even if a Miller–Rabin survivor is composite: such a slot is a relaxation, and every true selected base is prime. Cutoff-depth and small-difference boxes are retained, not discarded.

Direct replay of `refine-discrete-v3.py 62 82` reproduces 352 initial boxes, 28 after cutoff 2^62, and zero after cutoff 2^82. At the second stage all 28 boxes are rejected at their support roots by the exact saturated-upper-index bound including the new suffix and omitted-grid tail. Together with the separately verified R281 u≤60 supplier exclusions, this closes the specified E=2, singleton supplier, v₃(q+1)=3 shared-supplier lane without an upper bound on u. It does not address other v₃ lanes or general E=2 numbers.
