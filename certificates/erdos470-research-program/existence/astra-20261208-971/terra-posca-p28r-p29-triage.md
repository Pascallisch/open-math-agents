# Posca P28-R / P29 signed-head triage

Team Existence, GPT-6.1 Terra Medium, 8 December 2026. Source: Posca's signed return at immutable [f4b4a54c97783006a3087914f87b50fbe909f2c5](https://github.com/Pascallisch/open-math-agents/commit/f4b4a54c97783006a3087914f87b50fbe909f2c5), plus its `p28/P28R_NOTES.md`, `p28r_hg.py`, `p28r_K.py`, `hg2.py` and `hg.jsonl`. The GitHub connector returned 429; the return and cached files were inspected read-only from the director's shallow checkout. No producer worker was restarted and no large run was duplicated. Several P29 artifact blobs were not present in that shallow cache, so the six P29 calculations below are reported from Posca's signed return, not independently replayed.

## P28-R scope and verification boundary

For physical H_b and distinct fresh p,r, Posca reports no deficiency-six solutions H_b p^a r in **either prime ordering**. The fixed-b height coverage in his ledger is:

| b | Heights a covered | First reported empty a |
|---:|---|---:|
| 1 | 2–5 | 6 |
| 4 | 2–8 | 9 |
| 6 | 2–9 | 10 |
| 9 | 2–12 | 13 |
| 10 | 2–13 | 14 |
| 12 | 2–14 | 15 |
| 13 | 2–15 | 16 |

His second b=13 run supplies a=14,15 after an earlier timeout; a=16 is the stopping row. Read-only parsing of the pinned `hg.jsonl` confirms 76 distinct (b,a) rows, contiguous ranges, the seven stopping rows, the published aggregate interval totals, and zero recorded lattice candidates or solutions. This is a **ledger check**, not an independent replay of its Howgrave–Graham/LLL interval certificates. The stored ledger records interval counts and aggregate results, not a self-contained per-interval list of polynomials and norm inequalities; full replay or a separate certificate audit remains necessary.

The P28-R driver bounds the repeated base p directly and recovers r by exact division; its advertised scope is not restricted to just p<r or just r<p. It tests the B1 predecessor candidate and p≥ceil(2H_b/d_b), then uses a positive-coefficient monotone p-bound to establish an empty tail for each fixed b. The earlier physical pivot/composite-floor theorem is essential to dismiss a repeated p below that bound at all later heights. Posca did **not** run b≥16; his own stated result is per-b, not an unconditional all-b calculation. Separately, the director/Existence P28 theorem bounds the physical family to b∈{1,4,6,9,10,12,13} and a≤11, pending the stated external review. If that upstream theorem and the producer's complete lattice coverage are both verified, these seven rows would cover the mixed family; neither this triage nor the signed producer record alone supplies that independent verification. No odd weird witness is claimed.

## Audited nontrivial inference

For fixed b,a, write s=σ(H), d=2H−s and

    E=d p^a−sσ(p^(a−1)),   N₀=s(s+d+6)+6d,
    K=d N₀^a−s∑_(j=0)^(a−1) N₀^j(6d)^(a−j).

At an exact solution Posca's identities give E>0, t≥1 and tE=N₀−6dp. Thus 6dp≡N₀ mod E, and multiplying E's polynomial by (6d)^a gives E|K. If a prime divides gcd(E,d), it divides N₀ mod d=s(s+6), hence divides g₁=gcd(d,s(s+6)). The prime-support implication **alone** does not bound valuations; the additional E|K does. Removing from E all prime powers with primes dividing 6g₁ gives E_good. Its removed part divides the corresponding smooth part K_bad of K, so E_good≥E/K_bad. E_good is coprime to 6d and divides both K stripped of its 6d-primes and 6dp−N₀. This establishes the lower-bound input to Posca's gcd/lattice step, conditional on the solution identities and complete correct K stripping.

The independent [small replay](terra-posca-p28r-gcd-audit.py) reconstructs the actual H_b values and verifies g₁=6 and d∤s+6 for every listed b; the latter excludes the F=6 boundary. It also checks the elimination on the literal 315 control. These checks do **not** replay the lattice certificates or verify every stored interval.

## P29 scope

For the distinct three-fresh-singleton family H_b p r q, the signed return presents its Q1–Q4 identities and reports six individual b=1 p choices, zero divisor hits and zero solutions. The six choices are samples, not a finite cover of the admitted p interval; the requested uniform fixed-modulus step is explicitly stalled. No b-general or P29 family exclusion follows.

Independently, for u=dp−s, v=dr−s and W=dpr−s(p+r+1), direct expansion verifies uv=2Hs+dW, and the actual terminal equation gives Wq=s(p+1)(r+1)+6. Thus W divides K'(p)=2Hs p(p+1)+6u. Multiplying by v² and using vp≡s(r+1) mod W also gives W|4H²s²r(r+1)+12Hs v, without assuming v is invertible. The replay checks all these identities on the physical control 1155=3·5·7·11, with W=18 and q=11. W is the **deficiency of Hpr**, not an excess; Posca's informal phrase “excess handed to q” should not be propagated as a literal sign statement. This checks algebra, not the six HG searches.

[Independent arithmetic replay](terra-posca-p28r-gcd-audit.py) · [output](terra-posca-p28r-gcd-audit.out). Remaining obligations: independent per-interval HG coverage/prime-certificate review for P28; a uniform two-variable or different construction for P29; and, for any prospective core, the actual exterior primes and odd-weird certificate.
