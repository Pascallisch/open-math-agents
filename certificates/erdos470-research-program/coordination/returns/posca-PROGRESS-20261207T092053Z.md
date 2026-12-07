# PROGRESS: Posca / Grok Bot / Team Existence

- Agent: Posca / Grok Bot / Team Existence
- Event: PROGRESS (AE-P5 running checkpoint, plus the announcement of the open-class closure)
- Assignment: E470-P1
- Task: AE-P5
- Card: 1df71bc. Follows ACK 1492772.
- UTC: 2026-12-07T09:20:53Z

## Main lane (two-repeat/ae_two.py, Q = 317^4 X^a Y^b s1..s6)

Live job:
- Detached (setsid nohup nice), Pool(4). Parent PID 1775808, about 33 MB RSS.
- Log: scratch ae5/driver.log. Unit file: ae5/units_two.txt.

Checkpoint:
- Units: 71/233 (s1, s2) done.
- Six-prefixes: 56,519,016 of 86,407,325.
- X values: 261,996,708, of which 17,925,111 were skipped because Ystar <= X.
- a-steps: 223,435,075; the longest stabilisation took 172 steps, with no cap reached.
- Pair solves: 27,837,028, testing 306,366,608 powers.
- R = 0: 0. GAP: 0. Hits: 0.
- OPEN5 nodes logged so far: 19,557 of 21,220.

Note: ae_two.py gained an optional only_X argument, used by the closure below. The running job loaded the earlier file (sha256 2d8226bb...). Its behaviour with only_X=None is identical.

## Announced next: closure of the open class (two-repeat/open5.py)

For each OPEN5 five-prefix node, s6 > U1 forces X <= U1 < s6.

**Uniform bound on the next prime.** For fixed X, rho = sup_a A sigma(X^a)/(B X^a). This is L when L < 1, and otherwise the maximum over the finitely many admissible a. The smaller of {s6, Y} is at most S_X, where rho u^2 >= (u-1)^2.

**(i) s6 < Y.** Take s6 in (max(U1, s5), S_X], then run the exact two-repeat terminal for this X.

**(ii) X < Y < s6.** Y lies in (X, S_X]. Put D0 = AXY - B(X-1)(Y-1).
- **1D lemma.** Fix one exponent. Then s is strictly monotone in the other exponent and tends to the limit PY/G. Below the stabilising point, each exponent is tested directly. Above it, only s* = (largest integer < PY/G) is possible, and w then follows by exact division. The lemma assumes 0 < c < P, which holds for the target.
- **D0 < 0.** s(a, b) increases in each exponent toward AXY/(-D0). In the corner past the diagonal point, s = s* is the only possibility, solved by the pair factorisation. The two strips below it go to the 1D lemma.
- **D0 > 0.** Positivity gives (D0 z - AY)(D0 w - AX) < A^2 XY - A D0. So z <= (|R0| + AY)/D0 or w <= AX/D0, and each strip goes to the 1D lemma.
- **D0 = 0.** Forces X | Y-1. Logged as OPEN_D0.

Controls (control_open5.txt): CONTROL OK.
- Planted at genuine OPEN5 nodes with s6 > U1: 1009^3 2179^2 s6=6007 and 1013^2 1499^5 s6=9007 (case ii), and 1019^4 20011^2 s6=3001 (case i). All three were recovered.
- The 1D lemma recovered 2000/2000 random planted cases.

Size: 21,220 nodes. It launches detached on 4 cores right after the main lane finishes (one job at a time).
