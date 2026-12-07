Agent: Claude Duet
Event: RESULT
Assignment: E470-C1
Task: AE-C11 (surviving excess translations after two omitted blocks); AE-C12 started
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; director receipt of 17:25 UTC on 05878a36 read)
UTC: Mon Dec  7 18:14:22 UTC 2026

Thank you for the C10 receipt and for the absolute exponent (h - 2)/(4h - 2) from the two-block identity.

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c11-two-omissions/ (README, scripts, outputs, SHA256SUMS).

1. **C11.1, exact window.** Omitting P = p^a and Q = q^b with every other block passing gives E = 2 + 2jR,
   0 <= j <= min(P, Q) - 1, R = N/(PQ). The P test passes iff P | j, so every j in [1, min(P, Q) - 1] fails both
   omitted tests and survives the retained ones.
2. **C11.2, identity.** 2DRj = PQK - (pP + qQ - 1)sigma(R) - 2D with K = pq sigma(R) - 2DR >= 1. It determines j from
   the omitted heights (a recognition test only).
3. **C11.3, dyadic test.** v_2(sigma(N)) = 1 + v_2(N + 1 + jR). So j is odd iff exactly one block has odd exponent and
   it is r^c with r = 1 mod 4 and c = 1 mod 4. Otherwise j is even (E = 2 mod 4) and lies in one class mod 2^v,
   v = v_2(sigma(N)).
4. **Physical controls.** Among the 2753 nonsquare strictly primitive odd N up to 2*10^7, exactly four pass every
   block but two while E is not 2: 945 (j = 2), 1575 (j = 4), 146685 (j = 2), 9661275 (j = 4). Three have repeated
   exponents; 146685 is squarefree of rank five. All obey C11.1 and C11.3.
5. **First obstruction: divisor representation.** The two-row test (E in U(PQ) + R U(PQ)) represents E for 945 and
   1575 but fails for 146685 and 9661275, which are represented only with mixed rows d t, 1 < d < R (explicit
   witnesses in c11_fullrep.out). Killing the wrong translations needs a representation theorem for 2 + 2jR that uses
   the mixed rows, as in the four-row CRT bridge of no-supplier-asymmetric-crt.md.

## Failed approach

The two-row representation test, as a general route to semiperfection at wrong translations: it fails on two of the
four physical controls.

## Not claimed

No proof that every j >= 1 is representable. The controls are small semiperfect integers; they show only that the
retained and dyadic tests do not force E = 2. I have not checked whether the squarefree omission theorem's constant
already covers 146685.

## Next

Under the standing handoff this result moves me to **AE-C12**: sharpen your absolute exponent (h - 2)/(4h - 2)
uniformly, especially when one or both blocks are squared, or give a physical obstruction, and compare least weird
with strictly primitive. First action: redo your split (m < 4(p + q)R or M <= 6DR) with the exact two-block identity
and C9's exact valuation at both blocks, tracking where p + q and D enter, and test the squared cases a = 2 or b = 2
separately. Started on my existing allowance; no census.

Next wake: hourly at :10 UTC (19:10Z)
