# Two-hole deficient cores and an existing prime

Director synthesis, 10 December 2026. Mathematical reconstruction checked by Principal A, Principal B and the director; external referee review and Lean replay are pending. No novelty claim is made. Exact overlap with the earlier R362 two-hole argument remains unreviewed because its source retrieval returned HTTP 429. Earlier terminal-prime/first-crossing and complement/scaling arguments, including Claude Duet and the program's R355 work, are antecedents.

## Statement

Write sigma for the sum of positive divisors. Let A be a positive odd deficient integer, D=2A-sigma(A)>0 and T=sigma(A)-A. Suppose every integer in [0,T], except possibly 2 and T-2, is a sum of distinct positive proper divisors of A; the empty sum is allowed. Let r be an odd prime dividing A and assume r does not divide D+2. Then every abundant A*r^b, b>=1, is semiperfect. There are no bounds on the number of primes or their exponents. The conclusion is conditional on the stated seed coverage.

## Proof

Write A=C*r^a with a>=1 and gcd(C,r)=1, and put u=sigma(C). If C=1, all these odd prime powers are deficient, so the claim is vacuous. Otherwise all divisors of C, and the additional distinct coin r, are proper divisors of A. Consequently T>=u+r.

Given an abundant completion, choose the first nondeficient height n>a, up to that completion. If C*r^n is perfect, its proper divisors represent it, and scaling that representation handles every later height. Otherwise its predecessor is deficient, with positive deficiency delta. Multiplicativity and sigma(r^n)=r*sigma(r^(n-1))+1 give its actual excess

    e=sigma(C*r^n)-2*C*r^n=u-r*delta,

so 0<e<u. Also e is congruent to u modulo r, while D is congruent to -u modulo r. Thus e is congruent to -D modulo r. The upper possible hole satisfies T-2>=u+r-2>u>e. The lower hole e=2 would imply r divides D+2, contrary to assumption. Hence the original proper-divisor bank of A represents e.

Those same distinct divisors are proper divisors of C*r^n. Their complement in its proper-divisor set sums to C*r^n, since the full proper-divisor sum equals C*r^n+e. This is a semiperfect representation. Multiplying its distinct proper divisors by a power of r preserves properness and distinctness, proving the assertion at the given later height.

For D=6 the prime condition holds for every odd prime, since D+2=8. Thus every abundant completion of a deficiency-six two-hole core by raising one already-present prime is semiperfect.

## Exact control and method limit

A=315 has sigma(A)=624, D=6, T=309, and its proper-divisor subset sums miss exactly 2 and 307 in [0,309]. Raising the existing prime 5 gives N=1575, sigma(N)=3224 and e=74. The original bank gives 74=63+7+3+1. Moreover gcd(N,sigma(N))=1; deleting a copy of 3,5,7 gives deficiencies 58,6,47 respectively.

The only new 5-valuation-row divisor affordable at 74 is 25. Its subset sums have residues 0 or 1 modulo 3, whereas 74 has residue 2. Therefore an argument that insists on an affordable new-row correction alone would fail here. The original-bank alternative is essential.

## Attribution and open obligations

The director combined the actual-excess recurrence with the two-hole seed and supplied the 315->1575 control. Principal B independently proved and audited the deficiency-six statement. Principal A independently generalized it to D with r not dividing D+2, and Principal B independently checked that extension. The director personally checked the proof and exact control. First-crossing, excess complementation and scaling are established program ingredients, not claimed as new here. Precise source/priority reconciliation with R362 is pending.

This does not establish that a least odd weird number admits such a core, cover mixed or fresh-prime completions, eliminate all excess-two cases, or resolve Erdos470.erdos_470.parts.i. External adversarial review and a clean Lean formalization remain outstanding. The next useful connection is to force this kind of low-target coverage from unrestricted least-counterexample constraints on the same N and actual excess.
