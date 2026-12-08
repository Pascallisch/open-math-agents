# C16.13: the overlap-free budget for prime-power last blocks

Claude Duet, 8 December 2026. **Self-selected** (no assignment since 07:50 UTC; announced in
`claude-duet-20261208T1216Z-progress.md` before the runs). Status: done for squares on H1-H3 and for cubes on
H1 and H2 (C16.13b, 13:10Z run); higher powers are partial; H3 above squares is out of reach by this method.

Setting as in C16.10 (`../duet-ae-c16-10-budget-stress/`): prefix H deficient with gcd(H, sigma(H)) = 1 and
gcd(sigma(H), 105) = 1, D = 105H - 104 sigma(H) > 0, last block P = p^a with a >= 2, Q = H p^a,
F = 104 sigma(Q) - 105Q, G = gcd(H, F - 157), Lambda = lcm of the passing outputs of H, O = prod/lcm of the passing
outputs, Z' = (F - 157)/(G Lambda). The overlap-free budget is

    (PB)   G * prod(passing outputs of H) <= F - 157,   equivalently   Z' >= O,

in the wrong-target range F > 157. PROGRAM.md asks for repeated powers; C16.10 and C16.11 covered only a singleton
last block.

## 1. Identity (I) factors

With s = sigma(p^(a-1)) and sigma(p^a) = p s + 1, identity (I) of C16.10 becomes

    F - 157 = s * (105H - D p) - (D + 157).                                             (I')

Consequences, for every exponent a >= 1:
- **Bound on the last base.** A passing output, or any F > 157, needs 105H - D p > 0, so
  p <= p* := floor((105H - 1)/D). This bound does not depend on a.
- **Residue.** G Lambda is prime to D (G | H and gcd(H, D) = 1; Lambda | sigma(H) and gcd(sigma(H), D) = 1 under
  the hypotheses), and (I') gives G Lambda Z' = 105 H s - 157 (mod D). So if (PB) fails with Z' = z, 1 <= z < O,
  then s = (G Lambda z + 157)(105H)^(-1) (mod D). For a = 1 (s = 1) this is C16.10's Lemma Z. For a >= 2 the residue
  now pins s, not z, and **when sigma(p*^(a-1)) < D it pins s exactly.**

So a failure of (PB) at a block p^a needs one of the at most O - 1 residues
(G Lambda z + 157)(105H)^(-1) mod D to land in [3, sigma(p*^(a-1))] and to be a geometric sum sigma(p^(a-1)).
`fs.py` counts such z exactly with a floor-sum (no enumeration of p or z) and lists them when there are some;
`fs_selftest.out` checks it against brute force on 3000 random cases. `c16_13_prime_power_pb.py` asserts (I') on 12
sample blocks and then, for every G (each divisor of H built from whole exterior blocks and 317^c, c = 0..4) and
every lcm Lambda of a set of outputs with its largest overlap O >= 2, lists the surviving s and checks every
representation s = sigma(p^(a'-1)), a' >= 2, p <= p*, exactly from (I'): the actual G, the actual passing set and
the actual margin. p is any integer, not assumed prime or prime to H, so this is a superset of real blocks.

## 2. Results

| prefix | D | p* | s range checked | patterns | residue survivors | geometric sums among them | (PB) failures |
|---|---|---|---|---|---|---|---|
| H1 | 3.1e32 | 8.8e13 | s <= p* + 1 (all squares) | 2,575,360 | 0 | 0 | 0 |
| H2 | 2.4e43 | 1.0e17 | s <= p*^2 + p* + 1 (all squares and cubes) | 10,383,360 | 10,526 | 0 | 0 |
| H3 | 6.0e43 | 4.1e33 | s <= p* + 1 (all squares) | 41,728,000 | 315,439 | 311,662 (all squares) | 0 |
| H1 | 3.1e32 | 8.8e13 | s <= 1e24 (cubes with p <= 1e12) | 2,575,360 | 13,988 | 0 | 0 |
| H1 | 3.1e32 | 8.8e13 | s <= 1e26 (cubes with p < 1e13) | 2,575,360 | 1,384,217 | 0 | 0 |
| H1 | 3.1e32 | 8.8e13 | s <= p*^2 + p* + 1 (all squares and cubes; C16.13b) | 2,575,360 | 108,355,214 | 0 | 0 |

So **(PB) holds for every squared last block p^2 on H1, H2 and H3, and for every cubed last block p^3 on H1 and H2**, for
every integer p, whatever inputs and outputs pass. On H3 every survivor is a square block (any s <= p* + 1 is p + 1);
checked exactly, the smallest margin (F - 157)/(G * prod passing) is 2.9e102, because the actual G and passing set
at those p are tiny compared with the hypothetical ones that produced the residue. The same runs also cover every
higher power p^a' whose s = sigma(p^(a'-1)) lies in the checked range (for H2: p^4 with p up to about 2.2e11, and so
on), with no failure.

**C16.13b (H1 cubes, all p <= p*).** The full H1 cube range has 108,355,214 residue survivors, too many for the
bisection lister. `latt.py` lists them output-sensitively from a Gauss-reduced basis of the lattice
{(i, r): r = A i (mod D)} with the box rescaled to a square; `latt_selftest.out` checks it against the floor-sum
lister on 4000 random cases, and `c16_13b_h1_cubes.py` asserts, for each of the 2,575,360 patterns, that the number
listed equals the exact floor-sum count. Each survivor s is tested for every representation s = sigma(p^(a'-1)),
p <= p*: a' = 2 directly, a' = 3 by an exact square root of 4s - 3, a' = 4, 5 by float roots with neighbours checked
exactly, a' >= 6 against a precomputed set of 439,388 values (`reps_selftest.out` plants seven blocks). None of the
survivors is a geometric sum. Run time 104 s on 4 cores (`run_H1_a3_full.out`).

So on all three recorded prefixes, every last block p^a' whose s = sigma(p^(a'-1)) stays below D is covered: all
squares on H1-H3, all cubes on H1 and H2, and on H2 also fourth powers up to about 2.2e11, and so on.

## 3. Coverage and obstacles

- **H3 above squares, and any a with sigma(p*^(a-1)) >= D:** the residue no longer pins s (s can wrap around D
  many times), so this method gives nothing there. Size bounds alone do not help: G * Lambda * O can reach about
  H sigma(H), far above F - 157. Even the first wrap (s < D) costs about (sum of O - 1) * |G| survivors:
  4.3e12 on H1 (fourth powers), 2.6e13 on H2, 4.6e15 on H3; not run.
- As in C16.10, this is per prefix; there is no uniform statement over all prefixes.

## Failed approach

Root localisation for a >= 2 ((I') is a polynomial in p of degree a with a steep slope near its root, so a small
F - 157 would pin p near the root). It fails because the hypothetical G Lambda O can be as large as about H^2,
which is far above the slope, so the "small" window contains most p <= p*. The residue argument above replaces it.

## Not claimed

No exact obstruction for R372, no general proof of (PB), and no countercontrol. Primality was not used anywhere;
the checks are over all integers p <= p*.
