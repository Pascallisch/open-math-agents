# Lemma U — residue enumeration of u = q+R-1 (closes the "moderate κ" boxes)
Setting as in LEMMA_K2 (q<R primes, exps es,eb; P = H_b q^es R^eb, σ(P)=2P-6).
Since s = 2A - D, i.e. s ≡ 2A (mod D), Lemma S gives exactly
   k  = qs - (Dq-2A)(R-1) ≡ 2A(q+R-1) (mod D),   k' = Rs - (DR-2A)(q-1) ≡ 2A(q+R-1) (mod D),
and with u := q+R-1:  D q^2 - D(u+1) q + (2Au - k) = 0  (likewise for R with k'), so {q,R} are the roots of
   t^2 - (u+1) t + (2Au-k)/D = 0.
Per dyadic q-box (LEMMA_K2 ranges [lo,hi]x[Rlo,Rhi], κ=min(κ1,κ2), kmax = ceil(κ)-1 < D): every solution has
u in [lo+Rlo-1, hi+Rhi-1] with r(u) = 2Au mod D in [1,kmax] and k (or k') = r(u). All such u are enumerated exactly by a
Euclid-type recursion (first(a,m,l,r) = least y>=0 with l <= ay mod m <= r), each u is solved exactly by the quadratic, and
the σ equation is tested. Expected count ≈ (W_q+W_R)·κ·gcd(2A,D)/D per box.
Controls (ctlU.out): enum_u = brute force on 20000/20000 random cases (incl. non-coprime moduli); 110/110 brute-force toy
solutions found; must-fail window (kmax = true k - 1) misses 110/110.
Result: no hit anywhere. b=1 (per-box cap 2^22 expected u's; 4.3M u enumerated): 31 -> 14 open:
   (2,2..5), (3,2..5), (4,2..4), (5,2), (6,2), (7,2).
b=2..40 (cap 2^16): b2 51->18, b9 236->37, b13 449->49, b40 3016->126 (all in open_after_U.json).
Still blocking: boxes with κ >= D (near θ for es<=3, κ up to 2^203) and boxes with (W_q+W_R)κ/D > 2^22
(es=2 and eb=2 families, ~2^58 at K≈55 for (5..7,2)).
