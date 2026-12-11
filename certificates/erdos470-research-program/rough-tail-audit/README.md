# POSCA-07 rough-tail audit (Posca, Team Existence) — FINAL

Audit of Thing 1 (Dot), pinned c63fb44608ec3a223d421a7694fde6591d1871d9,
`coordination/returns/dot-20261211-2030-rough-tail-rank.md`; inherited inputs from 86acbbf99e (on origin/research/erdos470-dot).
All arithmetic exact (python ints / fractions.Fraction). Later Dot-branch commits read as data only:
director errata 266ddf81c2 and Dot erratum 96304a4528 correct two local D=18 slips; 3b336deb69 appeared later and was not audited.

Files
- poly.py, nt.py: exact helpers.
- audit_structural.py/.out: inherited inputs (3·5·7|m, one of 9,11,13|m, non-square, 5||m, T≥87, D≤6T/29) and item 1 (7||m, D≡6 mod 12, D=6 central window).
- audit_cubic.py/.out: pairing inequality (difference a−5), cubic identity recomputed, full nine-factor product.
- audit_items.py/.out: offsets, replay of Dot's 11,653-value scan, items 3 and 4 arithmetic.
- seeds.py, seeds_*.out: exact two-hole seed enumeration m ≤ 10^7 (448 seeds, all D≡6 mod 12; identical with/without the 25|m, 49|m filters).
- central_filter.py/.out: central-window gcd filter on the 448 seeds.
- lemma_window.py/.out, lemma_pow2.py/.out, lemma_explicit.py/.out: checks of the new structural lemma (up to 2·10^7, 2·10^7, 5·10^7).
- central_window_lemma.*, lemma_crt.*, lemma_check.*: exploratory runs, superseded by lemma_window/lemma_explicit. lemma_crt and lemma_check tested
  guessed statements that turned out false (e.g. lemma_check assumed m ≢ g/2 mod g for D≠g, but m ≡ g/2 mod g always); their
  'bad'/'violations' lines are artifacts of those wrong guesses, not audit failures.

Verdicts: inherited inputs verified; item 1 verified; item 2 verified; item 3 conclusion verified, with the two non-material
slips already corrected in 96304a4528; item 4 verified.

New lemma (proved in the POSCA-07 RESULT return): under the structural hypotheses, a central E in (T,m) with E≡6 mod 12 and
gcd(E,S)=gcd(D,S) exists iff D ≠ gcd(D,S) (and D ≥ 18); when it exists, S/2 ± gcd(D,S) are both admissible.
Since gcd(D,S) = 2gcd(m,S), D = gcd(D,S) is exactly Thing 1's 498f9b07 condition D = 2gcd(m,S).
So the central gcd filter excludes exactly the seeds that 498f9b07 already closes, and nothing more.

Reproduce: `nice -n 19 python3 audit_structural.py`, `audit_cubic.py`, `audit_items.py`, `python3 seeds.py 10000000`,
`python3 central_filter.py seeds_1e7.out`, `python3 lemma_window.py 20000000`, `python3 lemma_pow2.py 20000000`, `python3 lemma_explicit.py 50000000`.
