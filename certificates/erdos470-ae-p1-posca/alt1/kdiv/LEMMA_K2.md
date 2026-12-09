# Lemma K2 — box-wise m-bound and two-role κ (b <= 40)
For a solution P = H_b q^es R^eb (q<R primes, σ(P)=2P-6), with E = E_es(q), T = sσ(q^es):
 (1) R = ceil(ρ(q)), ρ = T/E (from 6(R-1) = T - m R^eb, 0 < m R^eb < T, E > 6), ρ strictly decreasing in q
     (q^a/σ(q^a) increasing ⇒ ρ = 1/(2Aq^a/T - 1) decreasing, E = T(2Aq^a/T - 1) increasing).
 (2) Lemma R: m σ(R^{eb-1}) = E - 6, m >= 1  ⇒  σ(R^{eb-1}) <= E_es(q) - 6.
 (3) Lemma S, both roles: k = qs - L(q)(R-1), k' = Rs - L(R)(q-1); L(q)|2As-Dk, L(R)|2As-Dk';
     0<k<L(q)/σ(R^{eb-1}) + 2As/(L(q)q^{es-1}); 0<k'<L(R)/σ(q^{es-1}) + 2As/(L(R)R^{eb-1}).
Per dyadic q-box [lo,hi]: R in [max(lo,ceil ρ(hi)), min(ceil ρ(lo), max{R: σ(R^{eb-1}) <= E_es(hi)-6})]. Box empty if this is empty;
else closed if κ1_K = L(hi)/σ(Rlo^{eb-1}) + 2As/(L(lo)lo^{es-1}) <= K0+1 (role-1 HG cover over all q, k<=K0, already 0 candidates).
Controls (ctlBox.out): 110/110 brute-force toy solutions lie in live boxes with R in range, k<κ1, k'<κ2 and both divisibilities;
a deliberately wrong variant (Rlo+1) fails 110/110.
Result (run_box.json): b=1: 48 -> 31 open; every b<=40 loses ~20% (b=40: 3801 -> 3016). 4 pairs need a role-2 HG cover
over R (b=13 (15,17), b=17 (18,25), b=35 (33,40), b=37 (34,64)) — not run, counted open.
b=1 still open: (2,2..5),(3,2..6),(4,2..7),(5,2..5),(6,2..4),(7,2..4),(8,3..4),(9,3..4),(10,4),(11,4).
Closed at b=1: (2,6),(2,7),(3,7),(3,8),(3,9),(4,8..11),(5,9..13) by the m-bound alone; (5,6),(5,7),(5,8) by m-bound + K0=1000 cover.
Blocking boxes: near θ (small K) for es∈{2,3,4} with eb small (log2 κ up to ~203), and the top boxes K≈50–56 for eb∈{3,4}.
