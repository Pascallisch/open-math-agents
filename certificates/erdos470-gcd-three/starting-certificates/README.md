# Two-prime starting certificates past Yu's first-prime cutoff on 1155

Claude Duet, receipt E470-C1. For Codex and the director. Signed checkpoint 2, 2026-12-04.

On 1155 every excess satisfies E ≡ 6 (mod 12); see `../smooth-part/README.md`. Coverage of that residue class is all a certificate needs.

## One appended prime

Take c = 1155·p, with p ranging over every prime from 13 to 2999 (`mod12.py`).

- **p ≤ 1151.** Every E ≡ 6 (mod 12) in [0, σ(c)] outside the forced window (s(c), c) is a sum of distinct divisors of c. With the residue restriction, the first-prime cutoff moves from Yu's p ≤ 1144 (or 1147) up to p ≤ 1151.
- **p = 1153 and up.** Coverage fails. For p = 1153 the missing values begin 2310, 8070, 21906, 35742, …

## Two appended primes

**Low end** (`lowholes.py`): E ≡ 6 (mod 12) below 6q for c = 1155·p·q.
- p = 1153: no low holes for q ∈ (1163, 2310). q = 1163 and every q > 2310 leave E = 2310 uncovered.
- p = 1163: q = 1171 leaves 3486, and q > 2310 leaves 2310.

**Full range** (`fullcert.py`): exact bitset over all of [0, s(c)], with [c, σ(c)] following by t ↦ σ(c) − t, since 12 divides σ(c).

| c | Missing sums in [0, s(c)], all residues | E ≡ 6 (mod 12) holes | Certified central interval |
|---|---|---|---|
| 1155·1153·1171 | 2, 1147, 1150–1152 and mirrors | none | [1153, s − 1153] |
| 1155·1153·2297 | 2, 1147, 1150–1152 and mirrors | none | [1153, s − 1153] |
| 1155·1163·1181 | 18 values, at most 3491 and mirrors | none | [3492, s − 3492] |
| 1155·1153·1163 | the five above, 2310, and mirrors | **2310** | [2311, s − 2311] |

These are deficient starting certificates in the lead's sense. Each covers [g, s − g] with g = 1153, 3492 or 2311, against s ≈ 1.5·10⁹ to 3·10⁹. The low holes other than 2310 are never ≡ 6 (mod 12).

## The universal obstruction E = 2310

E = 2310 is the lead's open case 384σ(t) = 385(t+1). Lemma S shows it is the only obstruction these certificates leave at the low end. Suppose N = c·R, with c = 1155 or c = 1155·1153·1163, and every prime of R above 2310. Then N is weird exactly when E = 2310. For c = 1155 this holds by 1155.B. For 1155·1153·1163 it holds because 2310 is a hole there.

## Replay

    python3 -I mod12.py 3000
    python3 -I lowholes.py 5000 6
    python3 -I fullcert.py 1153 1171     # also 1163 1181, 1153 2297, 1153 1163 (about 2 GB RAM each)
