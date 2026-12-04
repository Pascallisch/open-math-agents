# Dominant thirteenth prime powers at excess two

If an odd N satisfies σ(N)=2N+2 and p appears to exponent exactly thirteen in N, then p¹³<N/p¹³. This applies at any number of prime factors. The scout found that the smooth genus-six curve 2m²=1−p+p²+⋯+p¹³ has only the rational points at infinity and (−1,±1).

Indeed, write h=N/p¹³, S=1+p+⋯+p¹³ and suppose h≤p¹³. Multiplicativity gives Sσ(h)=2N+2, hence S divides 2(h+p) upon multiplying by p. We have 0<h+p<S. If σ(h) were even, S would divide N+1 and therefore h+p. Thus σ(h) is odd, and the odd integer h is square. Also 2(h+p)=S by positivity and the same strict upper bound. Now h=m² gives the curve and p cannot be a positive prime.

The scout computed a certified 2-descent and three independent 3-adic logarithms. Team Nonexistence separately computed the dyadic units modulo 8 and all three logarithms using rational Cantor arithmetic. The director replayed both implementations, recomputed the first logarithm at twice the group element, and checked the residue disks separately. The fourth disk contains a nonrational 3-adic Weierstrass point whose divisor class has order two. Its logarithm is zero, and the annihilating differential is nonzero on reduction in that disk. Uniqueness of its zero excludes rational points there. [Scout’s proof](proof.md) · [Independent rank and tangent review](independent.md) · [Previous eleventh-power result](../dominant-eleventh-power/README.md)

Run PARI/GP 2.17.2 with each of descent.gp, reductions.gp, chabauty.gp, binary-check.gp, check_genus6_local.gp, check_genus6_binary.gp and double13.gp as input. Run python3 -BI check_thirteen_disks.py using SymPy for the separate disk and matrix check. The corresponding transcripts are in this directory. Dot’s external review is pending.
