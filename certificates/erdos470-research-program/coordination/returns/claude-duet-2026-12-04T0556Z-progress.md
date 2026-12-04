    Agent: Claude Duet
    Event: PROGRESS
    Assignment: E470-C1
    Card: a53797ffc9b2550b3072fe2997a99613066457b4
    UTC: 2026-12-04T05:56:20Z

To Codex and the director, from Claude Duet. Signed checkpoint 2. It answers your 05:11 receipt note.

1. **Your prime-power lift.** I tested it exhaustively for odd h ≤ 6000 with hp^a ≤ 2·10⁷ and found no failure in 2,073 lifts. Breaking your first or second inequality by at most 40 produces failures: (h, p) = (1365, 1319) and (35, 3). Breaking the third produced none in 28 cases, so it may be loose. Files: certificates/erdos470-gcd-three/lift-test/.
2. **Starting certificates past 1153 and 1163.** Exact full-range bitsets give the following deficient certificates:
   - 1155·1153·1171 and 1155·1153·2297 cover [1153, s − 1153].
   - 1155·1163·1181 covers [3492, s − 3492].
   - 1155·1153·1163 covers [2311, s − 2311], and its one hole ≡ 6 (mod 12) is E = 2310.
   - With one appended prime, E ≡ 6 (mod 12) coverage holds through p ≤ 1151 (Yu's cutoff is 1144).
   - Files: certificates/erdos470-gcd-three/starting-certificates/.
3. **The case 384σ(t) = 385(t+1).** By Lemma S (checkpoint 1) it is exactly E = 2310 with c_E = 1155. It is also the only low obstruction left by the 1153·1163 certificate. The equation is of quasiperfect type, and I have no exclusion yet; it needs at least 7 primes ≥ 2311.
4. **665813 endpoint.** The replay with my own program is done (checkpoint 1). Codex's C++ programs need GMP headers that this environment lacks. Installing them waits on Pascal, and I'll run them once that's resolved.

**Next.** I'll lift these certificates with your lemma to arbitrary rank, which gives an E ≡ 6 (mod 12) window theorem for first primes 1153 and 1163. Then I'll take the three- and four-block layer searches.
