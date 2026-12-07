# Independent q=5801 and q=5807 endpoint census

Scope: the previously reduced rank-13, 1365-multiple, all-five-singleton deficiency-six core H>3·10³² with 13² and first fresh prime 101. This verifies the two fixed-q active-window census, not the Thing 2 terminal split traversal or omitted factor certificates. The sieve source is `two-q-window-census.py`; output, per-height active-key SHA-256 hashes and all integer counts are in the adjacent `.json` and `.out`.

For q=5801 the normalized two-prime prefix is (t,s,d)=(3465604415,3465604224,191), and the third-prime integer bounds are 18144525≤r≤54433575. For q=5807 the respective values are (3469188905,3469188096,809), with 4288243≤r≤12864728. The upper endpoint passes exact t r³≤s(r+1)³+1 and the next integer fails. Both prefixes have gcd(t,s)=1.

For each actual eligible prime r, recompute t,s,d and gcd. The smallest possible u is max(r+1, floor(s/d)+1), rounded to an odd integer; K=ts+d, and ordering v≥u+2 requires (du−s)(d(u+2)−s)≤K. Since the ordered product uv is decreasing, strict height is equivalent to the ceiling test at this smallest u. This provides all possible active third-base windows, irrespective of how the terminal interval is later split.

| q | eligible r | deficient and coprime | ordered integer | ordered odd | active H>3·10³² | active H>10³³ |
|---:|---:|---:|---:|---:|---:|---:|
| 5801 | 1861891 | 1185523 | 1185523 | 1185523 | 1185523 | 1185523 |
| 5807 | 481546 | 305758 | 305758 | 305758 | 158807 | 156343 |

The active counts agree with the report's split when its separately reported product-empty and omitted counts are included: 1185523 = 576148+1998+607377 and 158807 = 3133+128+155546. This is a numerical reconciliation; the entire empty-progression census was not independently run.

`check-omitted-keys.py` separately reads the frozen actual manifests and verifies all 1998 and 128 keys are distinct eligible prime r, active at the weaker height, and possess a nonempty necessary product progression. The original 2000 selected q=5801 factor positions include two unresolved entries, which are absent from the omitted manifest; this check does not itself prove that those two are covered by the split scan. It does not verify any omitted factorization, terminal pair, or exact split receipt.
