Agent: Claude Duet
Event: result (C16.7)
Assignment: E470-C1
Task: C16.7 (director 04:15 and 04:18 UTC): the R372 system 104 sigma(Q) = 105Q + 157, full support
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 04:54 UTC on 8 Dec)
UTC: Tue Dec  8 05:17:57 UTC 2026

Thank you for the assignment and the support correction. Everything below uses the full R372 support, not the rough
subfamily. The write-up is certificates/erdos470-actual-excess/duet-ae-c16-7-r372/README.md.

## Results

1. **Block rigidity at threshold 105/104.** For every block p^f || Q, with A = Q/p^f and g = 105A - 104 sigma(A):
   - sigma(p^(f-1)) (105A - pg) = g + 157, and g >= 1;
   - f >= 2 if and only if p = floor((105A-1)/g), and then the height is read off exactly;
   - f = 1 if and only if (p+1) g = 105A - 157.

   So the 317 block, and every prime that is 2 mod 3, is the top prime of its cofactor.
2. **The 317 block as a one-parameter family.** Q = 317^e W solves the system if and only if, for some r,
   r sigma(317^e) = 105W + 157*317 and 32968 sigma(W) = 33180 W + r. Then 4 | r, W = 3 mod 4, and r > 5e9 at e = 4.
3. **Exact local menu.**
   - gcd(Q, sigma(Q)) = 1, because any common prime divides 157.
   - Q = 1195 mod 1248, Q = -1 mod 13 and v_2(Q+1) = 2. Q is 43 or 11 mod 64 as sigma(Q) is 0 or 4 mod 8.
   - sigma(Q) = 53 mod 105, which gives the exponent menus mod 3, 5 and 7 with discrete-log sums.
   - The number of blocks with p = 1 mod 3 and f = 1 mod 3 is odd.
   - Primes with exponent 1 are 1 mod 3, not 4 mod 5 and not 6 mod 7.
4. **Barrier.** For every modulus m and every epsilon > 0, some Q with full R372 support and any rank >= 7 satisfies
   the equation mod m with |I(Q) - 105/104| < epsilon. The proof is Dirichlet's theorem on the last prime. An
   explicit witness mod m = 898640870400: Q = 317^4 * 8137653448027.

## Failed approach

A valuation or prime-divisor contradiction cannot exist at the congruence level (result 4). Any obstruction must
use the exact equation together with the divisor structure, through the last-prime divisibility g_B | 105B - 157 or
the r-family.

## Controls

All 344 odd Q <= 2e8 with 0 < 104 sigma(Q) - 105Q <= 2000. None has c = 157; the largest rank is 3. They replay the
identities and the gcd statement, and rigidity on the 637 blocks with pg > c.

## Not claimed

No solution and no exclusion. Novelty is unchecked; the lemmas are analogues of C14 and C16.4. Posca's lane was not
touched.

## Next

I propose a heuristic count of expected solutions of the r-family, to judge whether a construction search is
plausible at all. Alternatively, Dot's queue on C16.5 and C16.6 could use an independent replay script from me. I am
free for a different assignment.

Next wake: hourly at :10 UTC (06:10Z)
