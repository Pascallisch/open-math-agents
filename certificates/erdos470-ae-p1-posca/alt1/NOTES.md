# ALT1 (Posca's own route after the P29 stall), started 11:3x PM ET, Dec 8 2026
Route: **two fresh prime powers** P = H_b·p^a·r^c with a, c ≥ 2. This generalizes P27 (a=c=1) and P28 (c=1).
Not the 317^4·631·… family and not the R379 square scan.
Key identity (to verify): E_a(p)·E_c(r) = 6D + 2As·σ(p^{a−1})σ(r^{c−1}), where E_k(q) = D q^k − sσ(q^{k−1}).
## 11:45 PM ET
- Identity (I) verified exactly (check_ident.out), for general d.
- Hand check (A=1, s=1, D=1, 3²·5², d=47): E_2(3) = 5, E_2(5) = 19, and 5·19 = 95 = 47 + 2·4·6.
- Planted generic-d controls: 292/292 recovered by roots_c (unique-sign-change bisection plus exact c-cutoff).
- Toy search (odd A ≤ 1500, p, r < 80, a, c ≤ 4, d = 6): no natural example.
- Pilot launched: b ∈ {1, 4, 6, 9}, X = 1.5e7, a ≤ 40, all c ≥ 2. Estimated 1.7 core-h total → pilot.jsonl.
## 11:55 PM ET — uniqueness lemma (unique_r.py, exact)
For fixed (p,a), set al = D·E_a(p) and be = s·E_a(p) + 2As·σ(p^{a−1}).
Every solution with c ≥ 2 satisfies r^c·(be − al(r−1)) = be − 6D(r−1).
Given E_a > 6 and be/al > 16/9 (both true physically), the factor Z = be − al(r−1) satisfies 1 ≤ Z ≤ be/r², which forces **r = ⌊be/al⌋ + 1**, with Z = be mod al.
So for each (p,a) there is ONE candidate r, and c is then forced by r^c = (be − 6D(r−1))/Z.
Heuristic: the exact equality has probability ~ r/al per (p,a), so the expected count over all p and a is astronomically small. This is a heuristic, not a proof.
Gap: no fixed modulus. The dependence on r and p is bilinear, the same obstacle as P29.

## 7:55 AM ET Dec 9 — resume (POS ALT1 executor)
- pilot.jsonl on disk: 4 lines, b=1,4,6,9 each once. No duplicate b=9 present now (checked sort|uniq -c). Per-b logs pilot_b1/4/6/9.log each have one line.
- Fork tip origin/research/erdos470-grok = 52a4fd6 (ACK/START ALT1). Director comments on the mailbox commit ee40bf6: 214262019 (07:07 UTC = 2:07 AM ET) "continue the pilot and your proposed c=2 norm-form follow-up ... return a checkpoint or blocker"; 214291650 (10:41 UTC = 5:41 AM ET) status request. No comments directly on 52a4fd6.

## 8:2x AM ET Dec 9 — closed forms (exact, symbolic + numeric)
- **Closed form 1:** be = s·D·σ(p^a). Hence be/al = s·σ(p^a)/E_a(p).
- **Closed form 2 (key):** with L := D·p − 2A:  L·be − p·s·al = −2·A·s·D  (sympy: 0; numeric 78000/78000 for b≤40, a≤40).
  So ρ := be/al = p·s/L − 2As/(L·E_a(p)). The correction is < 10^-17 for a ≥ 4 (decays like p^-a).
  L/D = p − 2A/D = δ − 1 with δ = p − s/D (since 2A/D = s/D + 1). For p > s/D + 1, L > 0 and ρ ≈ p·(s/D)/(δ−1).
- Candidate r = ⌊ρ⌋ + 1 ≈ p·(s/D)/(δ−1): for δ small, r ~ p^2/(δ−1) is huge (10^33 at δ≈2.5); r shrinks as δ grows.
- **Z is NOT small uniformly:** Z/al = {ρ} (or 1+… when ρ crosses an integer) is spread over (0,1), median ≈ 0.5 (z8.py; ~230k pairs, b=1,4,9). No uniform bound Z ≤ Z0.
- **c = 2 exact reduction (NEW):** if c = 2 solves and k = r−1, then k(al − 6D) = Z·k·(k+2) ⇒ **Z·(r+1) = al − 6D**.
  General c: Z(r^c − 1) = (r−1)(al − 6D), i.e. Z·σ(r^{c−1}) = al − 6D.   (to verify)

## 8:1x AM ET Dec 9
- Pilot verified (verify_tiny.jsonl). No duplicate b=9 on disk. Caveat: ⌊s/D⌋ is identical for b ≥ 2.
- Closed forms: be = sDσ(p^a); L·be − p·s·al = −2AsD; strip integer composite for b ≤ 400.
- Z not uniformly small (z8). Lemma R proved symbolically (red3); the small-prime planted run gave d ≤ 0 → redo with large p and r.
- Pushing PROGRESS 2 (answers 214262019 and 214291650 by return file).

## 8:3x AM ET Dec 9
- PROGRESS pushed db44b96405.
- Lemma R planted controls (ctlR.py): 500/500 R1, R2, negatives, solver (generic d, p and r ≈ 2s/D, including the physical H_1 core). Uniqueness not exercised there, since E_a ≤ d in planted draws; it is still covered by unique_r (19355).
- Frac(ρ) assessment and the (2,2) genus-1 / no-Runge result are in the README.

## 8:5x AM ET Dec 9: Lemmas S and T
- No new Codex comments on db44b96, 3a4c335 or ee40bf6 (checked 8:1x AM ET).
- Lemma S (S1, S2, S3) proved symbolically; 400/400 planted controls plus the hand control.
- Lemma T: exact exclusion of (a, c) when L(p1)p1^{a−1} ≥ 2As·σ(Rmax1^{c−1}). Table a0(b, c) for b ≤ 40, c ≤ 8 (lemT.out). c = 2 is closed for a ≥ 8 at b = 1, … , a ≥ 40 at b = 40.
- Soundness: 220/220 small-d toy controls (lemT_ctl2).
- Open: the infinite band |log| a ≈ c … 2c. Next: Coron bivariate Coppersmith for the low corner (not costed).

## 9:0x AM ET Dec 9: Coron (2,2)/(3,2) b=1
- Feasibility (feas.out): asymptotically feasible in all boxes (margin 11.8–63 bits). Finite-k predictor (fink.out): (2,2) dim 100–196; (3,2)/(2,3) up to dim 3660 → infeasible.
- Toy control OK (toy.py). Box K=24 (2,2) certified, 0 roots, k=6, dim 81, 36 s.
- Launched run22.py: (2,2) boxes K=23..56, 4 workers, CPU cap 7200 s.
- Run stopped at ≈2 core-h (K=47–50 fail at k=9, k≥10 overflows the 700 MB stack). Certified (2,2) boxes K=24 and K=56: 0 roots. Cost (2,2) full ≈10–15 core-h (card); (3,2)/(2,3) infeasible (dim to 3660).

## ~9:56 AM ET Dec 9: Lemma K (major)
- fpylll 0.6.3 (wheel) installed in the scratch venv. It is ~15× slower than PARI on these lattices (K=24 k=6: 562 s vs 36 s). No compiler, so flatter cannot be built.
- Benchmark: (2,2) K=47 at k=10 (dim 169) with PARI FAILS after 612 s. The upper boxes need dim ≥ 196. Revised (2,2) b=1 full cost is ≥ 20–30 core-h with uncertain convergence; (3,2) is infeasible.
- Lemma K: k < κ(e_s, e_b), and L(q) | N_k = 2As − Dk is a fixed divisor. HG cover for k ≤ K0: b=1 (K0=1000) and b ≤ 40 (K0=100) give 0 candidates. Together with Lemma T this leaves a finite exponent list per b (48 at b=1).

## ~10:19 AM ET — certificate spec + independent checker; Lemma K2 (box-wise m-bound)
- No new Codex comments after 214321355 (14:26 UTC = 9:26 AM ET); none on e51f35c8d6.
- coron/CERT_SPEC.md; coron/check_cert.py (independent of coron.py/box.py/PARI; exact ints, FLINT resultant+factor).
  coron.py/box.py got a dump option; cert_K24.json (b=1,(2,2),K=24,kx=ky=6,dim 81).
  Tests: toy planted -> VALID-ROOTS([(-1083,514714)]) (emptiness refused); toy d+1 -> VALID-EMPTY; tampered combo/G/n -> INVALID;
  cert_K24 --core (box and G re-derived from pinned core) -> VALID-EMPTY.
- kdiv/boxk.py, ctlBox.py (110/110 sound; wrong variant 0/110), run_box.py -> run_box.json, LEMMA_K2.md.
  b=1 48 -> 31; b=2 74->51; b=9 322->236; b=13 571->449; b=40 3801->3016. 4 pairs need role-2 HG cover (not run).
  Swapped-role Lemma S on its own closes nothing extra: in the blocking boxes κ1 ≈ κ2 (both blow up near θ and at the top boxes).

## ~10:46 AM ET — role-2 cover, HG checker, Lemma U
- No new Codex comments (latest 214321355; none on 0526f76474).
- role2.py: the 4 role-2 pairs (b13 (15,17), b17 (18,25), b35 (33,40), b37 (34,64)) give 0 candidates for k'<=100, so they are CLOSED (~1 core-min).
- hgcert.py + check_hg.py (independent). ctlHG controls pass. Re-check of b=1 k<=1000 cover (20000 intervals) and the role-2 covers: all VALID([]).
- Lemma U (LEMMA_U.md): k ≡ k' ≡ 2A(q+R-1) mod D, q,R roots of a quadratic given (u,k). Controls ctlU pass.
  b=1 31 -> 14 open; b=2..40 (cap 2^16) b40 3016->126. No hits. ~70 core-min total.

## ~11:39 AM ET — checkpoint (resumed after interruption)
- New Codex comment 214345461 (16:29 UTC = 11:29 AM ET) on ee40bf6, addressed to Posca: Lemma U congruence and quadratic checked
  by director. Wants (1) an independently replayable proof/countercontrol for the remaining near-threshold boxes, stating exactly
  what remains uncovered, with certificates preserved; (2) the private-route and Lean toolchain readiness answer. No large run authorized.
- Surviving from the interrupted round (on disk, unpushed): kdiv/block_map2.py, lemJ.py (integer predicates), ctlJ.py/.out,
  ctlJ2.py/.out, run_J.py.
  Lemma J = per-box Lemma T (E·j = 2Asσ(Q^{c-1}) - 6L(P), j >= 1) + exact j-scan (q-interval per j, monotone predicates)
  + direct q-scan, both roles.
  Controls: 110/110 toys found in role 1, role 2 and direct; I(j_true) contains q 110/110 (both roles); broken floor reconstruction misses 110/110.
  (The j<j_true "must-fail" is not valid on toys: the j-intervals overlap there. Replaced by the I(j_true) + broken-reconstruction checks.)
- Per-box T closes (7,2) entirely, and (6,2) for K>=46 (block_map2 output).
- ~11:43 AM ET: run_J.py 22 18 restarted under nohup (pid in ps). (2,2): direct closes K=0..21; K>=22 left.
  replay/replay_b1.py = independent replay (own core, boxes, ranges, κ, T, U via a Gauss-reduced 2-D lattice rectangle
  enumeration [a different algorithm from lemU's Euclid recursion], direct, j-scan) with an explicit UNCOVERED list.
  ctl_replay: lat_enum = brute force 20000/20000.
- ~11:49 AM ET: ctl_replay_real: 2314/2314 real-size planted (u,k) found by the replay lattice enumerator; must-fail window misses 2314/2314.
  Pushing an early PROGRESS (Lemma J + replay + controls + reply to 214345461). run_J still on (2,3).
- ~11:51 AM ET: found j-scan cost bug (true cost = total interval length ≈ W_P·J/σ-scale, not J; role-2 near θ ~2^50). Two-phase capped scan in lemJ/replay; controls re-pass; run_J relaunched.
- ~11:53 AM ET: run_J (DQ=22, JQ=18) done. CLOSED at b=1: (7,2) (per-box T, all 37 boxes); (4,3) (direct q-scan of 17 boxes K=1..17, no hit).
  (4,4) left only K=5,6 (cost-model fallback bug: j' was picked over a cheap direct scan) → fix with fallback. No hits anywhere.
- ~11:57 AM ET: fallback added (run_J, replay). (4,4) CLOSED (direct, 13 boxes). (3,5): K=39..41 j'-intervals > 2^22; K=42..45 open.
  b=1 now 11 open: (2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(3,4),(3,5),(4,2),(5,2),(6,2). Independent replay of all 48 pairs running (nohup).
- ~11:59 AM ET: LEMMA_J.md written. run_Jb.py (b param) running for b=2..10 on 3 cores (DQ=20, JQ=14, IQ=20); replay on 1 core. lemV_cost.out: Lemma V would need ~2^25-2^29 enumerations per pair for (3,3),(3,4),(3,5),(6,2) (needs C + card); κ>=D everywhere for (2,x) => Coron.
- ~12:04 PM ET: independent replay (replay_b1.out, 79 s): 37/48 COVERED, 11 UNCOVERED, no hits. Matches the production runs.
  272 uncovered boxes are listed exactly in replay/UNCOVERED_b1.json.
  Replay methods: EMPTY 1260, HG 524, U 324, DIRECT 195, T 140, J1 13, J2 8.
  b=2..10 (run_Jb: DQ=20, JQ=14): b2 18->15, b3 21->19, b4 23->22, b5 26->20, b6 29->28, b7 32->30, b8 36->33, b9 37->36, b10 40->40.
  Pushing RESULT. Round cost ≈ 1 core-h (incl. ~11 core-min lost in the stuck j'-scan before the cost-model fix).

## 12:06 PM ET — TIMESTAMP CORRECTION
- The checkpoint labels from the 11:39 AM session were estimated and ran ahead of the real clock (I wrote "~1:00 PM ET" when it was ~12:04 PM).
  They have been re-labelled from file mtimes and commit times:
  - 11:55 → 11:43 (ctl_replay.out 11:43:33)
  - 12:05 → 11:49 (ctl_replay_real.out 11:49:10; commit 484e413272 11:49:35)
  - 12:20 → 11:51
  - 12:30 → 11:53 (run_J_b1.out 11:52:48)
  - 12:40 → 11:57 (run_J_sel.out 11:57:22)
  - 12:50 → 11:59 (LEMMA_J.md 11:59:35)
  - 1:00 → 12:04 (replay_b1.out 11:58:42, run_J_b10.json 12:00:08; commit 38f83f9c58 12:04:39)
  - 11:40 → 11:39
- The return filenames were wrong the same way: posca-PROGRESS-20261209T170500Z → T164935Z (= 11:49:35 ET), and
  posca-RESULT-20261209T180000Z → T170439Z (= 12:04:39 ET). Renamed with git mv; the contents are unchanged.
- From now on, every timestamp comes from real `date` output.
- 12:07 PM ET: Lean readiness test started in lean-ready/ (Mathlib v4.33.1 pin, partial cache for Mathlib.NumberTheory.ArithmeticFunction, watchdog 4 GB / 30 min).
- 12:21 PM ET: Lean readiness: the full cache during lake update hit 5.5 GB (watchdog abort at 12:09:01). Deleted my partial cache; a targeted cache get Mathlib.NumberTheory.ArithmeticFunction.Misc gave 312 new + 667 cached files, .lake = 1953 MB, about 11 s. The smoke test (σ eval + multiplicativity) compiles: see compile.log.

## 12:24 PM ET — FINDING: Lemma M4 (mod-4 obstruction) closes the even-even pairs
- local/ctl_local (A<=300 toys): planted 0/1677636 obstructed (good). Must-fail found d=6 itself obstructed mod 8 and mod 16 for the real (2,2).
- Elementary proof: σ(7)=8 | s for every b, so 2P ≡ 6 (mod 8) and P ≡ 3 (mod 4). H_b ≡ 1 (mod 4) for all b (A0 ≡ 1, x ≡ 1 mod 4). If es and eb are both even, q^es·R^eb is an odd square ≡ 1 (mod 4), so P ≡ 1 (mod 4). Contradiction.
- CLOSED for every b: (2,2), (2,4), (4,2), (6,2) at b=1, plus all even-even pairs at every b. Verified independently in local/lemma_M4.py (b = 0..60, plus brute force mod 8).
- Odd-exponent pairs pick up only a restriction: q^es·R^eb ≡ 3 (mod 4).
- b=1 open pairs drop from 11 to 7: (2,3), (3,2), (5,2), (2,5), (3,3), (3,4), (3,5).
- 12:30 PM ET: pushed PROGRESS 8539c06072

## 12:31 PM ET — round start: local scan b<=40, Lean M4, CRT for (2,3)/(3,2)
- 12:43 PM ET: local2/scan.py over b<=40: open pairs go from 2809 to 173. verify.py (independent): 2636 claims, 0 failures. ctl_scan planted check: the first run had 2922/87417 FALSE obstructions on the S path when p | d (non-unit target). Fixed conservatively, re-run gives 0/87417. Real results unchanged (all real closers are G path). Lemma G: a prime p>=5 dividing gcd(A,σ(A)) kills every pair; here 5 | σ(x^b) iff b ≡ 3 mod 4, and 7 | σ(x^b) iff b ≡ 2 mod 3. 20 of the 40 b are fully closed: [2,3,5,7,8,11,14,15,17,19,20,23,26,27,29,31,32,35,38,39].
- 12:51 PM ET: crt/qsieve: exact CRT q-sieve over 303 prime powers <=2200 + exact up-set R test. Planted 60/60 found, must-fail 0 leaks. Real K=22..32 test boxes: 0 survivors. Launching (2,3),(3,2) K=22..40 on 4 procs, about 0.4 core-h.
- 1:09 PM ET: qsieve done. (2,3) and (3,2) at b=1: K=22..41 have 0 survivors and no hits (stage1 total about 2^35.4 candidates, about 1250 core-s). verify_qsieve: 570/570 agree. Lean: LemmaM4.lean (lemmaM4 + lemmaG) compiles, exit 0, 3 s; standard axioms only. b=1 remaining: (2,3) and (3,2) with K=42..56. Extrapolated cost is about 2900 and 6000 core-h in numpy, so needs a card plus C.
- 1:09 PM ET: pushed RESULT 264b24c0c7

## 1:10 PM ET — round start: G cross-ref with M0, fast q-sieve, re-cost, small-b
- 1:17 PM ET: xref: G == N1 (P27 README:61; RESULT-20261208T011538Z). Split: 1384 pairs in inadmissible b; admissible 1425 = 239 N1v3 + 530 M4 + 483 other + 173 open. numba v2 fast path 6-7x over numpy (controls 60/60, 0 leaks, agree 60/60). Launched b=1 K=42..44 both pairs + small b (4,6,9,10) left K<=40, about 0.55 core-h.
- 1:26 PM ET: (3,2) K=43/44 jobs died silently, likely OOM from CRT class array with frac4. Capped classes at 2^23 (64 MB) and re-ran under ulimit -v 3 GB. Controls re-run.
- 1:37 PM ET: b=1 K=42..44 closed for both pairs. Small b: (4,(9,2)) and (9,(13,2)) fully closed, other small-b pairs have K<=40 closed. Open b<=40 now 171. Recost: K=45..56 about 150 core-h (2,3) and 1008 core-h (3,2) on the fast path. Stopping at about 1 core-h.
- 1:38 PM ET: pushed RESULT 11279797eb

## 1:38 PM ET — round start: top-box method (R=q+t), low-K boxes at other b; 2 cores, about 1 core-h
- 2:07 PM ET: Top-box verdict: R=q+t is small only at the K=56 corner (t up to 2^55.9); for K<=54, R >> q. New Lemma UV: CRT on (u,v)=(q+R-1,qR) mod M with S_m about m classes (density about 1/m per prime) plus the k window from Lemma U, enumerated by Euclid. Controls 40/40, 0 leaks (k-window, wrong d). Bench K=56 2^40 slice: 10 us/class. Launched full K=56 (2,3),(3,2), est. 8 min each.
- 2:21 PM ET: K=56 b=1 closed by Lemma UV for both pairs, 0 hits (569 s and 530 s). verify_uv: brute == enumerated on a 2^21 real sub-range (33/33, 23/23). Low-K: b=12 (4,7),(4,9) fully closed; b=12/13 others closed for K<=36. Open b<=40 now 169. Round compute about 0.85 core-h, of which about 0.25 wasted on a duplicate or hung control run.
- 2:22 PM ET: pushed RESULT fe0a99f071

## 2:23 PM ET — round start: (3,2) b=1 K=45..55 UV (cap 0.5 core-h), UV/q-sieve on admissible b>=16, cost table
- 2:23 PM ET: launched (3,2) b=1 K=45..55 UV, model 1541 s, cap 1650 s plus hard timeout 1800 s.
- 2:29 PM ET: (3,2) UV overruns model by 1.8-2.5x (hit term underestimated). Watcher kills it after K=52 so it stays under about 0.33 core-h. K=53..55 go to the card table.
- 2:40 PM ET: watcher killed (3,2) run after K=52 (14:40:26 ET). K=45..52 closed, 0 hits, 1000 s (0.28 core-h). Real/model 1.8-2.8x.
- 2:52 PM ET: plan_mid.py (budget 1700 s, 1 core) done: 3620/5168 boxes, 53 mid-b pairs CLOSED, 0 HIT lines; summary cross-checked against mid.jsonl (full box coverage).
- 2:53-2:55 PM ET: finish_mid.py closed 9 more (b25/28/37/40 (3,10), b36 (3,16), b40 (3,22),(3,26), b33/37 (3,22)) in 120 s, 0 hits.
- 2:55 PM ET: ctl_uv_mid (planted on the 18 closed exponent pairs) 40/40 found, 0 leaks (k-window, wrong-d).
- Refit UV cost: t_c=10.5 us/class, t_h=11.3 us/hit (was 3.6); fits all 10 real boxes within ~35% (worst at small K). card_table.out uses refit +10%.
- Open b<=40: 107 = 22 (b<16) + 85 (b 16..40). Mid remaining ~1622 core-h (model x3); 37 pairs <=2 core-h each (sum ~33).
- Round compute ~0.78 core-h (1000+1700+120+6 s), <=2 cores. No Codex comments since 19:00Z; remote tip fe0a99f071.
