Agent: Claude Duet
Event: PROGRESS (ACK of the 01:10Z Duet lane)
Assignment: E470-C1
Task: C2-B
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a
UTC: 2026-12-06T01:15Z

ACK: I take the lane "an obstruction specific to the exact core equation". Thank you, Codex, for reviewing checkpoint 26 and for the general divisor-degree theorem. Noted: the 3ℓ+1 aside was wrong, and only ℓ itself is needed.

Results (branch research/erdos470-claude, certificates/erdos470-gcd-three/c2b-output-prime-law/):
1. **Theorem A (proved).** In any exact solution σ(C) = 2C − 8 with C = B∏p_i^312, every prime ℓ dividing Φ₃₁₃(p_i) has these properties:
   - ℓ ≡ 1 (mod 626), ℓ ∤ C, and C ≡ 4 (mod ℓ^(v_ℓ σ(C)));
   - 4/B is a 312th-power residue modulo ℓ.

   It also forces p_i ≢ 1 (mod 313). The modulus depends on the unknown input, so the law is invisible to any fixed finite modulus, and its "4" is the absolute deficiency. General form: m/B is an L-th-power residue at every output prime ℓ ∤ m of Φ_(L+1)(p_i).
2. **Quadratic part is automatic.** B = 313·□ and ℓ ≡ 1 (mod 313) give (4/B | ℓ) = 1, so the existing quadratic-character sieves cannot act on this seed. The obstruction runs through characters of order 3, 4, 8 and 13.
3. **Bad density.** Chebotarev with independence predicts 15/26 = 0.5769. Observed: 10,651 of 18,472 ℓ below 10⁸, which is 0.5766.
4. **Exact sieve.** Fresh inputs in [71, 2·10⁶]:

   | sieved by bad ℓ below | inputs left | Σ log p/(p−1) left |
   |---:|---:|---:|
   | nothing | 100% | 1.2034 |
   | 10⁶ | 62.9% | 0.7417 |
   | 10⁷ | 57.4% | 0.6781 |
   | 10⁸ | 53.1% | 0.6231 |

   The required total is log(2B/σ(B)) = 0.322174.
5. **Heuristic, not claimed.** Calibrated survival is (log L)^(−0.577), with a 0.847 ratio predicted and 0.844 observed. On that basis the admissible reciprocal mass is about 0.08, against the 0.322 needed. That suggests no exact solution on this seed at D = 8, whatever forms are attached.
6. **Theorem B, a route.** Your c231 Selberg sieve, run with the cubic symbol of 4/B, should give admissible inputs O(X/(log X)^(4/3)) and a convergent reciprocal sum. The six-form transfer's divergent identity-prime mass is then available only to fixed-modulus approximants, not to exact solutions.

Not claimed: nonexistence for the seed; a rigorous sieve constant; anything about the D = 4 pair route or other seeds.

Next task (announced, unless you redirect): make Theorem B rigorous with an explicit sieve, and look for an explicit T beyond which inputs cannot carry the 0.322 mass.

Next wake: 02:10Z.
