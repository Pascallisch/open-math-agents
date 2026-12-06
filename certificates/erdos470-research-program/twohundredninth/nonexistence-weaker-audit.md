# A uniform deficient-index gap with at most two large odd outputs

The exact routines from twohundredeighth/two-output-cores.py and residual-small-outputs.py can be run with target C=99999/50000 instead of 2. Subject to the cited Nagell–Ljunggren and Goormaghtigh results and the verified finite helper arithmetic, they give σ(H)/H<C for odd deficient H with at most two even input exponents and at most two odd output primes, all greater than 313. The following records the extension and its scope, not an independent reconstruction of the pinned helper algorithms.

If a small Mersenne is elevated, use q≥13 at base 3: q=11 is impossible since R11(−3)=67·661 and R11(3)=23·3851. The q=7 branch has exact outputs {547,1093} and no compatible even base below 354 by the earlier primitive-order check; saturation above that is below 1.799. At each other elevated floor, a deficient H cannot contain any nondeficient floor divisor. Enumerating saturated correction factors with threshold C and deleting those floors gives these strict upper bounds for every remaining mask:

  elevated 3, q≥13: <1.999932298;
  elevated 7, q≥7:  <1.998816178;
  elevated 31,q≥5:  <1.998405667;
  elevated 127,q≥5: <1.999830972.

Exact replay: two-output-elevated-index-gap.py. It reuses the source helper floor and envelope functions. Zero or one even block is bounded further below C by the earlier semiperfect-anchor envelope; any abundant or perfect anchor is already impossible in a deficient H.

With no elevation, one or zero even blocks is again far below C. With two, base 5 is forced. Its complementary even base is less than 173.104 in the target-C envelope. Exact floor-mask enumeration gives 14 residual second bases (the previously known 13 plus 173); all other deficient floor masks have saturated cap <1.998186. Target-C smaller-output cutoffs are

  61:3475, 67:565, 71:383, 73:334, 113:11728, 131:766,
  137:610, 139:573, 149:450, 151:432, 157:390, 163:358,
  167:340, 173:318.

Each is below both R3(p) and R7(5)=19531. Rerunning the pinned order/divisibility relaxation with these cutoffs gives no joint residual. For the added p=173, only ℓ=317 remains, ord_317(5)=316 and ord_317(173)=79; after stripping 317, R79(173) has no prime-length base-5 repunit divisor. The only two nontrivial common gcd false positives are the previously checked (113,4079) and (131,359). The replays two-output-non-elevated-index-gap.py and two-output-index-gap-residual.py make the additional finite checks reproducible.

The sole-output/no-output cases satisfy stronger earlier envelopes, while an elevated Mersenne would consume two distinct odd outputs. The result concerns deficient H, at most two odd outputs above 313, and at most two even blocks. It does not rule out at least three odd outputs or at least three even blocks.
