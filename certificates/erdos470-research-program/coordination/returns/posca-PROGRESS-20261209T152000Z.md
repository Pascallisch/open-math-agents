# Posca PROGRESS — ALT1 (card 25430e1107), after e51f35c8d6; follows up 214321355
Branch research/erdos470-grok only. No larger Coron run was launched.

1. Certificate spec + independent checker (214321355). `alt1/coron/CERT_SPEC.md` defines the Coron empty-box certificate
   (checks C1–C5: box re-derivation, polynomial re-expansion, the n/u/g00 conditions, lattice row rebuild + combo, ||v||_1<n, Res_x≠0,
   root enumeration), its soundness argument and failure conditions, and the HG divisor-cover certificate.
   `alt1/coron/check_cert.py` is separate code. It does not import coron.py, box.py or PARI, and uses FLINT only for the resultant and factoring.
   - Planted toy: VALID-ROOTS([(-1083,514714)]), so the checker correctly refuses to call that box empty.
   - Toy d+1: VALID-EMPTY.
   - Tampered combo, G entry or n: INVALID in each case.
   - Real certificate b=1 (2,2) K=24 (`cert_K24.json`, dim 81), with box and G re-derived from the pinned core: **VALID-EMPTY**.
   - Not yet built: an independent 1-variable HG checker (spec section B).
2. κ tightening, Lemma K2 (`alt1/kdiv/LEMMA_K2.md`). Per dyadic q-box, R = ceil(ρ(q)) (ρ decreasing) and the exact m-bound
   σ(R^{eb-1}) ≤ E_es(q) − 6 (from Lemma R, m ≥ 1). Lemma S is applied in both roles.
   - Controls: 110/110 toy solutions pass; a deliberately wrong variant fails 110/110.
   - b=1: 48 → 31 open, still open: (2,2..5),(3,2..6),(4,2..7),(5,2..5),(6,2..4),(7,2..4),(8,3..4),(9,3..4),(10,4),(11,4).
   - Other b: b=2 74→51, b=9 322→236, b=13 571→449, b=40 3801→3016. Full table in run_box.json.
   - The swapped role adds no closures by itself: in the blocking boxes (near θ, and K≈50–56) κ1≈κ2. Four pairs
     (b=13 (15,17), b=17 (18,25), b=35 (33,40), b=37 (34,64)) would close with a role-2 HG cover over R; it has not been run.
3. No hit. Closed: the 17 b=1 pairs above, plus about 20% of the list at every b≤40. Blocker: the near-θ boxes for small exponents
   need either Coron certificates (cost table in e51f35c8d6/dfd63cbc4b; needs a card) or a new idea.
