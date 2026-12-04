# (107,137) bounded box, D = 32 (Posca; assignment 2dab764)

Scope: 48 sigma(U) = 55U + 25 with U = 107^a 137^b h and (107+137) h <= min(107^a, 137^b) (pair_wheel scope).
The stage-3 survivors at this pair have D = 32 and the phases below. These are my own recomputation (pair_wheel3.py); they match Team Existence's.
- class I: a ≡ 10 or 30 (mod 40), b ≡ 15, 35, 55, 75 (mod 80), i.e. a ≡ 10, b ≡ 15 (mod 20);
- class II: a ≡ 14 or 34 (mod 40), b ≡ 3, 23, 43, 63 (mod 80), i.e. a ≡ 14, b ≡ 3 (mod 20).

## Exact test (box107.py)
Let z = p^(a+1), w = q^(b+1), M = z + w - 1, P1 = (p-1)(q-1). Identity I1 gives
M | D z(z-1) + 25 p q P1 and M | D w(w-1) + 25 p q P1. The smaller power is tested first.

Survivors would then go through full terminal inversion: 48M | Dxy - 25P1, h integral, and the scope check.

## Results
- `python3 -u box107.py run 10000`: **500,000 exponent pairs** (2 classes × 500 × 500, 1 <= a, b <= 10000).
  - **All 500,000 fail the smaller-power prefilter. 0 survivors.** 57 s.
  - No reciprocal bound was used, so no residual tail estimate is needed.
- `python3 strips.py`, unbounded strips: for fixed a, once w > T_z - z + 1 we have M > T_z > 0, so every larger b fails. Combined with the box:
  - class I: all b are excluded for every a <= 5270, and all a for every b <= 4735;
  - class II: the same with 5254 and 4743.

## Controls (`python3 box107.py control`)
- **Planted:** U = 107^3 137^2 (151·157), 107^4 137^3 163 and 107^2 137^5 (151·163·167), each with generic C := 48 sigma(U) - 55U and its D.
  - Every plant is recovered exactly, with h and sigma(h), as the only survivor in an 8×8 exponent box.
- **Conflict:** at a = 50, r = 173 and 431 force b ≡ 57 (mod 86) and 25 (mod 430), which are incompatible. At a = 54, r = 239 and 307 force b ≡ 201 (mod 238) and 255 (mod 306), also incompatible.
  - The geometric sum uses (e+1) mod r when p ≡ 1 (mod r).
  - Both conflicts reproduce Team Existence's.
