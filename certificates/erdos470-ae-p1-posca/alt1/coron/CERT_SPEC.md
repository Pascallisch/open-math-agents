# Certificate spec — Coron empty-box certificates and HG divisor-cover certificates (ALT1, card 25430e1107)

## A. Coron empty-box certificate (`cert_*.json`)
Claim: for core H_b, exponents (e_q,e_R)=box_meta.exps, dyadic index K, there is no integer (q,R) with
q in [lo,hi] = box_meta.q, R in [blo,bhi] = box_meta.big and F(q,R) := 2A q^e_q R^e_R - s σ(q^e_q) σ(R^e_R) - 6 = 0.

Fields: G {"i,j": coeff}, dx, dy, X, Y, kx, ky, u, n, g00, combo (list of len (dx+kx+1)(dy+ky+1)), claimed_roots, box_meta{b,exps,K,q,big}.

Checks (all exact integers; `check_cert.py`, independent of coron.py/box.py/PARI; uses FLINT only for resultant and factoring):
- C1 (box, --core): from pinned V,x recompute A,s,D, p1=nextprime(floor(s/D)), qmax=floor(2s/D)+2;
  lo=max(p1,ceil((2A+2^K D)/D)), hi=min(qmax,floor((2A+2^{K+1}D)/D));
  blo=max(floor(sσ(hi^e)/E_e(hi)), lo), bhi=floor(lo s/L(lo))+1 (contains R=ceil(ρ(q)) for q in [lo,hi], ρ decreasing);
  must equal box_meta. q0=(lo+hi)//2, y0=(blo+bhi)//2; require X >= max(q0-lo,hi-q0), Y >= max(y0-blo,bhi-y0).
- C2 (--core): G == F(q0+x, y0+y), expanded by the checker's own binomial code.
- C3: g00=G(0,0) != 0; gcd(g00,XY)=1; W = max |g_ij| X^i Y^j; u ≡ 1 (mod |g00|), u >= W; n = u X^kx Y^ky.
- C4: rows rebuilt: for i<=kx, j<=ky: x^i y^j X^{kx-i} Y^{ky-j} q(xX,yY), q = g00^{-1} G mod n (symmetric residues);
  n X^i Y^j for the remaining monomials of [0,dx+kx]x[0,dy+ky]. v = Σ combo_t row_t. Require ||v||_1 < n,
  X^i Y^j | v_ij, h = v/(X^iY^j) != 0.
  Soundness: every row polynomial is ≡ 0 mod n at any root (x0,y0) of G (|x0|<=X,|y0|<=Y), so n | h(x0,y0), and
  |h(x0,y0)| <= ||v||_1 < n, hence h(x0,y0) = 0 over Z.
- C5: R(y) = Res_x(G,h) != 0 (R = αG+βh, so every common root has R(y0)=0). Every integer root y0 of R with |y0|<=Y is
  found by factoring R over Z; for each, G(x,y0) must not vanish identically and its integer roots |x0|<=X are listed.
- Verdict VALID-EMPTY iff C1–C5 pass and the list is empty (must equal claimed_roots=[]); VALID-ROOTS(list) otherwise; INVALID(reason) on any failed check.
Coverage: a family is closed by Coron only if the union of certified boxes covers every dyadic K for which the HG/Lemma-K route does not apply; each box is a separate certificate.
Failure conditions: any INVALID; resultant 0 for all short vectors (box must be split or kx,ky raised); ||v||_1 >= n.

Tests (`check_toy.out`, `check_K24.out`): toy planted -> VALID-ROOTS([planted]) (emptiness correctly refused); toy d+1 -> VALID-EMPTY;
tampered combo / G entry / n -> INVALID; real (2,2) b=1 K=24 with --core -> VALID-EMPTY.

## B. HG divisor-cover certificate (Lemma K route)
Claim: for core H_b and k in [1,K0], no q in [p1,qmax] has L(q)=Dq-2A dividing N_k=2As-Dk except the listed candidates
(each then exactly rejected: L|N_k, R, primality, σ test). Stored per k: g1=gcd(D,2A), N'' (stripped), the HG lattice
parameters and the output short vectors / candidate lists (run_all.jsonl, run_b1.jsonl). Re-check: recompute N_k, verify
each candidate exactly; HG soundness is the same argument as C4/C5 in one variable (root of h over Z within |x|<X).
Producer: kdiv/hgcert.py (same algorithm as kdiv.hg_cover, records per interval r_lo,r_hi,B,m,t, the qflll combo, roots).
Independent checker: kdiv/check_hg.py (no kdiv/hg2/PARI; exact ints, FLINT factor). Checks H0 (core, N_k, range), H1 (g1, N2
stripping), H2 (brute window), H3 (contiguous intervals, tail: Dp*tail_lo-Ap > N2), H4 (B = min x', rows rebuilt, n||v||^2 < B^{2m},
X^k | v_k, roots), and found-set equality.
Controls (ctlHG.out): 4 planted divisors (window/early/middle/late) found; tampered combo, dropped interval, shrunk interval,
false root, hidden root all INVALID. Re-check (recheck_hg.out): b=1 k=1..1000 (20000 intervals) all VALID([]); role-2 covers
of the 4 pairs (400 covers) all VALID([]).
