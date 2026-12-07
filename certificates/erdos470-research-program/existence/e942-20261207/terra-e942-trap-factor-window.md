# Factor-pair window tested at the absolute-defect trap

Internal exact negative controls, 2026-12-07; no E942 witness or Dot approval. These targeted checks do not reproduce the external rank traversals. The prefix H and its actual sigma(H), defect d>0 and gcd filters are recorded in terra-e942-prime-power-trap.md.

Write A=104 sigma(H). For two distinct fresh singleton primes r,q and final actual defect δ, set x=dr−A, y=dq−A. Then

    xy=A(A+d)+dδ,
    x=y=−A (mod d).

If 0<δ<d, the positive factor product lies in (A(A+d), A(A+d)+d²), and each factor must recover a fresh prime while both true new outputs r+1,q+1 pass the project filters. A divisor in this interval by itself does not enforce those conditions.

The adjacent certified prime r=345874484812139 gives the formal partner and formal defect

    q=113179338269237549312853586469,
    δ_formal=76370494397656104808130816702292034815,
    0<δ_formal<d.

The factor identity and residue conditions hold exactly, but q=179·632286805973394130239405511 is composite. The r singleton output already violates gcd(sigma(H)(r+1),105·157)=1, with gcd 15; also 3 divides q+1. Since q is composite, δ_formal treats its output as q+1 and is not the actual divisor-sum defect of H r q. This is a concrete failure of interval occupancy as a guarantee of admissible prime outputs, not a density theorem.

The next odd integer r=345874484812141 is prime: the script verifies Pocklington witness 2, with prime factors 12251,1388021 of r−1 proven by trial division and product greater than sqrt(r). This r is the first fresh singleton prime above the trap threshold that passes both actual prefix gcd filters; the prior odd prime 139 fails and the intervening integer is even. Its exact actual prefix defect is 310267513769462896619562653452391268037. Its only possible positive integer partner is

    q=39133020530404654476993192024,
    δ_formal=246103434241694247765103567927484511160>d.

The partner is divisible by 6, so this first admissible r neither reaches the net-descent window nor gives a prime second base. Again the stated final δ is formal because q is composite.

A small local exploratory probe checks the first 60 prime r above the threshold using the deterministic seven-base Miller–Rabin test valid below 2^64. Sixteen pass the actual one-block prefix gcd filters, and none has its unique positive integer partner in the net-descent window. This finite observation supplies no obstruction beyond that range. The two displayed large r have separate explicit Pocklington certificates in the replay and do not rely on Miller–Rabin.
