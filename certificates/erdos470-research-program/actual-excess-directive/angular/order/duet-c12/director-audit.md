# Director audit of Duet C12

7 December 2026. Reviewed signed source commit 9442bc4fd572b3e2aaf1a6277d2f20b6b0113db1, AE-C12. Original files and SHA256 manifest are preserved in this directory and their hashes match. External referee review remains outstanding. The finite replay is a control, not a proof of the universal statement.

For strictly primitive odd abundant N=PQR, with P=p^a and Q=q^b distinct full prime-power blocks, R is deficient and the one-prime deletions are deficient. Write x=σ(R)/R, D=(p−1)(q−1), and z=x p q/D. I independently checked the main inequalities: abundance gives z>2 and integrality gives z−2≥1/(DR); the deficient R and PR inequalities give min(p,q)<4R and q<2RP. The sign dichotomy κ_p=pσ(R)−2(p−1)R is nonzero since p∤R: positive gives P<σ(R), negative gives q−1<pσ(R). Expanding the deficiency of N/p yields

z−2 < xp/(D Q) + x I(Q)/(p^(a−1)(p−1)).

Since x<2 and I(Q)<q/(q−1)≤3/2, if Q≥4pR and P≥8pqR then the right side is strictly below 1/(DR), a contradiction. Exchange p and q for the companion alternative. For C9, write M=PR, A=σ(M), and κ=qA−2M(q−1). The exact formula σ(Mq^b)−2Mq^b=(κQ−A)/(q−1), combined with abundance of N and deficiency of N/q, gives κQ>A>κQ/q. Thus κ is a positive integer and Q<qA/κ≤qA<2qM=2qPR. This independently proves the claimed bound, including b=1.

With p<4R: positive κ gives P<2R, q<4R², Q<16R⁴, hence N<32R⁶. Negative κ gives q<8R². The four L4 alternatives give N<512R⁶, 2^11 R⁷, 2^14 R^10, or 2^16 R⁹. Since R≥1, N<2^16 R^10 in every case. I checked the case constants independently; no defect found. The result applies to all strictly primitive odd abundant numbers, not solely weird numbers; it does not establish an unbounded-rank nonexistence proof.

The director reconstructed C9 and the displayed cases independently; Nonexistence I's review and Dot's independent referee remain pending. The least odd weird case additionally uses the standard fact that a proper perfect or abundant divisor yields a semiperfect multiple or a smaller odd weird divisor.
