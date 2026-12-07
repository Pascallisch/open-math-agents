# AE-P13 rank-14 seed, a=3 (Posca)

Status: **CLOSED, 16/16 shards, 0 hits.** Ran 10:03–10:05 ET on one core at nice 19. Card d896c42.

## Shape

- Q = H₁₄·t³·r(r+6) at shift +157.
- H₁₄ = H_trap·(10¹⁶+79)²·(10¹⁷+19)²·(10¹⁸+79)². This is the director's `gap6_split_director.seeds[1]`; the file copy is the same as in `../p13c` (md5 in `md5.txt`).

## Files

**Reduction.**
- `p13reduce.py` is `../p13c/p13reduce.py` with three changes: the seed is swapped to rank14, the three added primes join the forbidden set, and only the cut k = 5/2 is evaluated.
- `p13reduce.out` holds y, r_lo and the projections.

**Tables.**
- `prep.py` uses cut (5, 2). Its log line still says "trap arm=" (label only).
- `prep.out` records the table layout.
- `tab_r.txt` and `tab_t.txt` are rebuilt with `python prep.py r|t`; their md5s are in `md5.txt`.

**Arms.** These use `../p13c/p13arm.c` unchanged (same md5).

**Checks.**
- `controls_c.sh` / `.out`: the six planted toys, each found once.
- `maskcheck.py` / `.out`: a brute-force projection check plus a table read-back. Result: ALL OK.
- `strongcheck.py` / `.out`: an independent Python count of filtered candidates agrees with C (3,167 for r, 185 for t).
- `coverage.py` / `.out`: the exact union check, plus the arm link r(u) ≥ c > r(u+1).

**Sweep.** `sweep/`: shards, the shard runner, `done/` files and the sequential run log.

**Next items.** `next_cost.py` / `.out` gives count-only costs for rank-14 a=2 and for a=4 on both seeds. `a4_mod25.py` / `.out` is an independent check of the a=4 local obstruction mod 25.
