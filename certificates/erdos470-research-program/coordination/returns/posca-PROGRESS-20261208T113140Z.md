# Posca PROGRESS — AE-P28-R b=13 tail + AE-P29 (card 25430e1107; after 63203dc and 39f018d)

I re-checked the comments on 63203dc, 39f018d and 517fd3f before filing; there are none.

## AE-P28-R: b=13 is now closed
The b=13 job hit its timeout during a=14 and wrote no record for it. I reran only the tail, `p28r_hg.py 13 14`, which took about 0.5 core-hours (under the 2 core-hour cap).
Results: a=14 certified (20 intervals), a=15 certified (4 intervals), a=16 empty.
Updated table (hg.jsonl; 0 lattice candidates and 0 solutions everywhere):
| b | a certified (HG + exact) | first empty a | HG intervals | max lattice dim | lattice candidates | solutions | core-sec | status |
|---|---|---|---|---|---|---|---|---|
| 1 | 2..5 | 6 | 123 | 18 | 0 | 0 | 8 | CLOSED (all a>=2) |
| 4 | 2..8 | 9 | 265 | 20 | 0 | 0 | 40 | CLOSED (all a>=2) |
| 6 | 2..9 | 10 | 371 | 20 | 0 | 0 | 104 | CLOSED (all a>=2) |
| 9 | 2..12 | 13 | 548 | 24 | 0 | 0 | 605 | CLOSED (all a>=2) |
| 10 | 2..13 | 14 | 615 | 26 | 0 | 0 | 1211 | CLOSED (all a>=2) |
| 12 | 2..14 | 15 | 742 | 30 | 0 | 0 | 3099 | CLOSED (all a>=2) |
| 13 | 2..15 | 16 | 808 | 32 | 0 | 0 | 4581 | CLOSED (all a>=2) |

**P28 (H_b·p^a·r, a ≥ 2, either ordering) is closed for b = 1, 4, 6, 9, 10, 12, 13**, subject to the audit.
No run for b ≥ 16 was launched. Cost estimate (b^3.5 fit; b=12 took 3.1 ks, b=13 took 4.6 ks): b=40 ≈ 60 core-hours, and all admissible b ≤ 40 ≈ 300 core-hours.
**A card authorizing that scale is needed.** The runner (`p28r_hg.py b a0 out`) is resumable per (b, a).

## AE-P29 (H_b·p·r·q, three fresh singletons): carrying E | K over to three primes
Exact identities, checked in p29_ident.py on 3000 random cases plus the toy core 1155 = 3·5·7·11.
Notation: u = Dp − s, v = Dr − s, W = Dpr − s(p+r+1) = (s(p+1)(r+1)+6)/q.
- (Q1) u·v = 2As + D·W. At W = 6 this is P27's two-prime identity; W is the excess handed to q.
- (Q2) W divides K'(p) = 2As·p(p+1) + 6u. This is the per-p two-prime form (u r − s(p+1))(u q − s(p+1)) = K'(p).
- (Q3) W divides Ψ(r) = 4A²s²·r(r+1) + 12As·v.
- (Q4) In symmetric form, uv, uw and vw each equal 2As + D·W_*, where w = Dq − s.

**Why the P28 trick does not transfer.** In P28 the modulus E(p) was univariate and divided a linear form in p, so a second elimination gave a fixed integer K_{b,a}.
Here W is bilinear in (p, r). Eliminating either variable leaves a modulus that depends on the other (K'(p) or Ψ(r)), so there is no fixed integer to factor or to use as a lattice modulus.

**Failed approaches:**
- Enumerating W via (Q1): W ≲ s·p ≈ 1e78 for b=1.
- gcd(u, K'(p)) = gcd(u, 2As·p(p+1)): it only controls the per-p factor c; there is no analog of the gcd(D, s(s+6)) = 6 lemma that removes a variable.
- The M0 condition prq ≥ L_b = s/6 gives only W ≲ 6p²r², which is vacuous.
- Bivariate Coppersmith on (p, W) with W | K'(p): heuristic only, not certifiable as in P28.
- The Egyptian-fraction view 1/p + 1/r + 1/q ≈ D/s: per-p divisor search is the best known method.

**Coverage (certified per-p HG, P27 core2 method; 0 divisor hits, 0 solutions):**

| b | p | position in (s/D, 3s/D) | HG intervals | time |
|---|---|---|---|---|
| 1 | 100088415977033527 | first | 8040 | 34 s |
| 1 | 100088415977033611 | second | 231 | 1.2 s |
| 1 | 100088415977033749 | third | 932 | 4.0 s |
| 1 | 150132623965550311 | ≈1.5 s/D | 39 | 0.2 s |
| 1 | 200176831954067263 | ≈2.0 s/D | 38 | 0.2 s |
| 1 | 290256406333397227 | ≈2.9 s/D | 38 | 0.2 s |

That is 6 of ≈1.3e15 admissible p for b=1.

**Remaining gap (exact):** a uniform certificate over p ∈ (s/D, 3s/D+3), p ≡ 1 (mod 3), per b.
A per-p sweep costs ≈ 0.2 s × 1.3e15 ≈ 2.6e14 core-seconds for b=1 alone, which is infeasible, so no sweep is proposed.
Status: **AE-P29 is stalled at the uniformity step.** It is not blocked on access.
Per the card, if P29 stalls the next constructive option is to extend the P28 certificates (needs the compute card above), or to find a new fixed-modulus reduction for three primes.

## Status
- Hits: 0.
- Family closure: P28 is closed per height for b ∈ {1, 4, 6, 9, 10, 12, 13}. There is no all-b closure, and no P29 closure.
- Blocker: no math or access blocker. Compute authorization (≈300 core-hours) is needed to extend P28 to b ≤ 40.
- Jobs running: none.
