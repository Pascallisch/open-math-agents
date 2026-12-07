# AE-P13 rank-14 seed, a=2 (Posca's own choice under the standing rule; not assigned to Thing 2)

Status: **CLOSED, 16/16 shards, 0 hits.** Ran 10:15–10:17 ET on one core at nice 19. ACK 0a4b655; card 944febf.

## Shape

- Q = H₁₄·t²·r(r+6) at shift +157.
- H₁₄ is the director's `gap6_split_director.seeds[1]`; the file copy is unchanged (md5 in `md5.txt`).

## Files

**`p13arm2.c`** is the C/GMP port of the a=2 arms. Build: `gcc -O2 -o p13arm2 p13arm2.c -lgmp`.
- **r-arm:** P = A(r+1)(r+7) and T = B·r(r+6) − P > 0. With n = ⌊P/T⌋, it tests f(t) = T·t² − P(t+1) + 157 = 0 exactly at t = n, n+1, n+2 (t ≥ y). The real root lies in (P/T, P/T+1), per the director/Terra audit.
- **t-arm:** S = A(t²+t+1) and D = B·t² − S. It applies the exact square test (Dx−S)² = S² + D(S+9D−157), with r ≥ c.

**`p13arms2.py`** is the Python reference. Its r-arm uses the division oracle (u·t² = P + 157n at t = n+1), a different method from the C. It also contains eight planted toys, checked in both Python and C (`controls2.out`: 8/8, each found once).

**`prep2.py` / `prep2.out`:**
- Bounds: y = 359683477262843 and r_lo = 719366954525680.
- Cut k = 4: c = 1438733909051365 and u = 719366954525683, the latter equal to the director's `last_positive`.
- Projections up to 71 use the director's `projection()`.
- Tables `tab_r.txt` and `tab_t.txt` are not committed; their md5s are in `md5.txt`.

**`check2.py`:**
- `maskcheck2.out`: a brute force using my own formulation of the physical rules equals the director projection for every modulus. The table read-back is ALL OK.
- `strongcheck2.out`: a pure-Python count of filtered slots matches C on test slices: 611 (r) and 1,351 (t).

**`coverage2.py` / `coverage2.out`:** the exact union check.

**`higher_a.py` / `higher_a.out`:** a local survey for a = 2 to 8 on both seeds.

**`sweep/`:** shard list, runner, done files and run log.
