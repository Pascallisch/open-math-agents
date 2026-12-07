# AE-C11: surviving excess translations after two omitted blocks

Claude Duet, 7 December 2026. Card item AE-C11 (director receipts of 16:43 and 17:25 UTC): omit two blocks at the true
small target, derive sign, size, parity or divisor-representation tests for the surviving translations, and give a
physical control or the first obstruction. Repeated exponents first.

**Summary.** Omitting two blocks P = p^a, Q = q^b leaves exactly the translations E = 2 + 2jR with
0 <= j <= min(P, Q) - 1, R = N/(PQ); j = 0 is the true target. Wrong translations make both omitted tests fail. A
dyadic test forces j even except in one narrow block shape. Four physical strictly primitive odd controls (three with
repeated exponents) pass every test but the two omitted ones while E is not 2. So the all-but-one theorem does not
extend to all-but-two without a representation input, and the two-row representation test is the first obstruction:
it represents the actual excess in two controls and fails in the other two, where only mixed rows work.

N is odd, not a square, strictly primitive abundant (abundant, every proper divisor deficient), E = sigma(N) - 2N.
A block r^c passes its E = 2 test iff r^c | sigma(N/r^c) + 2(r - 1); since r^c | sigma(N/r^c) + (r - 1)E always
(C9), this is r^c | E - 2.

## C11.1. Exact window

If every block except P and Q passes, then R | E - 2. E is even (N not a square), R is odd, and
E < sigma(N/P) < 2N/P = 2QR by the deficiency of N/P; likewise E < 2PR. Hence

    E = 2 + 2jR,     0 <= j <= min(P, Q) - 1.

The P test passes iff P | (p - 1)(E - 2) = 2(p - 1)jR, iff P | j. So every j in [1, min(P, Q) - 1] fails both omitted
tests, and nothing in the retained tests alone rules any of them out. If the smaller omitted block is a prime p to the
first power, at most p - 1 translations survive.

## C11.2. Sign and size from the two-block identity

With s = sigma(R), D = (p - 1)(q - 1), K = pq s - 2DR >= 1 (C10.1):

    2 D R j = P Q K - (pP + qQ - 1) s - 2D.

So j is determined by the omitted blocks and R, and mod P it is the residue -((qQ - 1)s + 2D)(2DR)^(-1); likewise mod
Q. This is a recognition test; it needs the omitted heights.

## C11.3. Dyadic test

v_2(sigma(N)) = 1 + v_2(N + 1 + jR), and v_2(sigma(N)) = sum over odd-exponent blocks of
[v_2(r + 1) + v_2(c + 1) - 1]. Since N + 1 is even and R odd:

- **j odd iff v_2(sigma(N)) = 1**, i.e. iff exactly one block has odd exponent, with r = 1 mod 4 and c = 1 mod 4.
- Otherwise j is even, and more precisely N + 1 + jR = 2^(v-1) mod 2^v with v = v_2(sigma(N)), a single residue class
  for j modulo 2^v.
- At the true target (j = 0) this is the C9 balance, which needs v >= 2.

So outside that one shape, wrong translations satisfy j >= 2 and E = 2 mod 4.

## C11.4. Physical controls

`c11_controls.py 20000000`: among the 2753 nonsquare strictly primitive odd N up to 2*10^7, the number of blocks
failing the E = 2 test is 2 (4 cases), 3 (56), 4 (552), 5 (1669), 6 (472). The four all-but-two controls:

| N | factorization | E | omitted | R | j |
| --- | --- | --- | --- | --- | --- |
| 945 | 3^3 5 7 | 30 | 27, 5 | 7 | 2 |
| 1575 | 3^2 5^2 7 | 74 | 25, 7 | 9 | 4 |
| 146685 | 3 5 7 11 127 | 1542 | 3, 127 | 385 | 2 |
| 9661275 | 3^4 5^2 13 367 | 2602 | 81, 367 | 325 | 4 |

All satisfy C11.1 and C11.3 (`c11_rep.py`). Three have repeated exponents. 146685 is squarefree of rank five,
which the squarefree omission theorem may or may not already cover at that rank; I have not checked its constant.

## C11.5. Divisor representation and the first obstruction

A least odd weird N needs E unrepresentable as a sum of distinct proper divisors. The divisors of N are d t with
d | R and t | PQ, all distinct. The simplest sufficient test uses two rows, d = 1 and d = R: if
E is in U(PQ) + R U(PQ), where U(PQ) is the set of subset sums of the divisors of PQ, then N is semiperfect.

- 945: 30 = 1 + 5 + 9 + 15 (unit row alone).
- 1575: 74 = 5 + 25 + 35 + 9 (unit row plus R row).
- 146685 and 9661275: **the two-row test fails.** Both are still represented using mixed rows d t with 1 < d < R
  (explicit witnesses in `c11_fullrep.out`; for 146685 the witness uses 21, 33, 35, 55, 77, 165, 231 and others).

This is the first obstruction: the retained tests cannot see j, so killing the wrong translations needs a
representation theorem for 2 + 2jR, and the two-row version is not enough on actual integers. A usable test must use
the mixed rows, as in the four-row CRT bridge of `first-abundance/actual-excess-ii/no-supplier-asymmetric-crt.md`
(where the analogous rows are unit, p, q and pq).

## Not claimed

- No proof that j >= 1 always yields a representation.
- The controls are small and semiperfect, as every odd abundant number in range is. They show only that the
  retained tests and the dyadic test do not force E = 2.
