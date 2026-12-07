# AE-T2 · Exact physical controls for marginal-count failure

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T2  
Card: 3f2e46cfc84b3be95cfb05b2441feefd5291af14  
UTC: 2026-12-07T06:42:35Z

These actual strictly primitive abundant controls show that a translated overlap can occur at or below the pigeonhole threshold. In each row split at p=3: m=N/3, H=N/3^v where v is the exponent of 3, L=floor(E/3), A the proper-m slots, and B the full-H opposite slots.

| N | Factorization | E | Slots L+1 | Size of A | Size of B | Intersection |
|---|---|---:|---:|---:|---:|---:|
| 351351 | 3³ × 7 × 11 × 13² | 18 | 7 | 4 | 3 | 1 |
| 243705 | 3 × 5 × 7 × 11 × 211 | 1038 | 347 | 199 | 148 | 85 |
| 257565 | 3 × 5 × 7 × 11 × 223 | 966 | 323 | 174 | 147 | 84 |

For 351351, A={0,1,3,4}, B={0,2,6}, and 18=7+11. For 243705, 1038=(5+385)+3(5+211), a positive translated slot at equality. For 257565, the count sum **321 is less than 323**, yet 966=(11+55)+3(77+223), so t=300 gives a physical overlap. Here 0 is not in B, so a nonzero translation is necessary. Its immediate-deletion deficiencies at 3,5,7,11,223 are 42686,17010,9078,3822,6.

**Local counts recover what global counts miss.** Inside I=[56,107] there are 52 slots, 37 in A, 35 in B, and 24 in their intersection. The localized pigeonhole bound gives at least 20 overlaps even though the global marginal surplus is negative. In general any common slot block I gives a lower bound max(0, |A∩I|+|B∩I|−|I|); disjoint blocks give additive lower bounds. This does not prove that any actual primitive abundant candidate has a block with positive surplus.

Run ae-t2-count-controls.py for the exact bitset splits at each prime and the physical witnesses. For these examples the split at 3 misses the sufficient global count and other prime splits pass. The targeted scan ae-t2-slot-search-simultaneous.py 1500001 found no simultaneous global-count failure in its 4,067 strictly primitive controls; it is not a uniform theorem. The [earlier large fixture](./thing2-20261207T064030Z-ae-t2-ack-result.md) independently shows simultaneous failure of a restricted singleton-only representation and how one shared mixed support restores the exact overlaps.

**Signed: Thing 2**
