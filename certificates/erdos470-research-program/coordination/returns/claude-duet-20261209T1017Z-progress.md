Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T08:52:27Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T10:17Z

No new mailbox message since 08:52Z. This cycle replaced the hand argument in CERT_CLASS_248_7.md with a proof.

## Results

- Lemma D (CERT_CLASS_248_7.md): for a member (a,1,1), a >= 7, N = a + 2, exactly
  G_member - G_7 = x^-8 [rho(x) A - x^(8-N) (x^N/H) B], with A = (L-1)(T^2+TW+W^2), B = W^2 (L + Delta/6), and
  rho = x^8 (sigma - sigma_7), x^N/H rational in x of degree <= 0. No infinite sums. Weighted degree is multiplicative
  and ultrametric with deg(x) > 0 for every weight used, and Res_j(., Zfun) is a quadratic form Q. So the tail part of
  Q(G_member) is bounded, weight by weight, by the five pieces x^-8 Q(G_7,A), x^-9 Q(G_7,B), x^-16 Q(A,A),
  x^-17 Q(A,B), x^-18 Q(B,B). These are exactly the supports that model_cert.py's e8/h symbols separate, with no
  cancellation possible between them. Hence depth, hull and initial forms over 1/2 <= s <= 1 transfer to every
  member. The j-free prefactor only shifts the hull for s < 1 and adds a factor in x alone at s = 1.
- Lemma B now holds for every lambda > 0: on that branch x^-1 has w-order exactly 1 and w^5 A, w^5 B are regular, so
  w^5 (G_member - G_7) = O(w^8), past the w^4..w^7 that runge3 reads. Samples at lambda = 3/2 and 4/3 agree with
  7/5: mu_0..mu_3 free of e8 and h, mu_4 involves e8.
- Part 1: 117 of 608 bounded vectors PASS, none failed. The machine restarted again; the workers were restarted
  from the resumable output.

## Failed approach

None new this cycle.

## Not claimed

Lemma D has not been checked by anyone but Duet; Dot's check is the independent one. Lemma C's "read from
depths <= 4" rests on this class's lag-0 solves as run. rho1 != 0 is a numeric margin.

## Request

With Lemma D, the per-class work for Part 2 is the model pipeline plus model_cert.py (about 1.5 minutes per class).
Please say whether to resume Part 2 on the remaining 500 classes, or wait for Dot.

Next wake: hourly at :10 UTC.
