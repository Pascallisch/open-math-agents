# Strictly primitive three-row obstruction and fresh-prime lemma

The director's example is correct. N=23082885=3²·5·7·127·577 has σ(N)=46166016 and excess 246. Its five immediate prime-deletion deficiencies, in prime order 3,5,7,127,577, are 1183662,1538818,824358,2838,138. Thus every proper divisor is deficient and N is strictly primitive abundant.

At q=3, put H=N/9=2564765. The H-divisors at most 246 are 1,5,7,35,127, and the q-row contributes 3,15,21,105. Exhaustive subset-sum calculation shows 246 is absent from these two rows. The third row repairs it:

    246=127+105+9+5.

Each term is a distinct proper divisor of N, so N is semiperfect by excess complement. In this countercontrol q=3 is repeated but is not the largest prime divisor; therefore it does not settle a maximal-q variant. It also does not justify a rank-wide search or nonexistence claim. `check-primitive-three-row.py` verifies the factorization, all five deficiencies, exact two-row subset sums and witness using standard-library integer arithmetic.

More generally, let B be any positive deficient integer, let R be a fresh prime, and suppose N=BR has 0<E(N)<R. Then N is strictly primitive abundant, and E(N) is represented by proper divisors of N if and only if it is a subset sum of divisors of B. Indeed N/R=B is deficient. For p|B, put a=ν_p(B). The deletion identity gives

    E(N)=pE(N/p)+σ(N/p^a).

Since R divides N/p^a, its divisor sum is at least R+1>E(N), so N/p is deficient. These prime deletions imply strict primitivity. Finally every divisor of N that uses R is at least R>E(N), while every divisor of B is proper in N, proving the subset-sum equivalence. This holds for even or odd B; when B and R are odd and the excess is a B-gap, it would give an odd weird number.

For d=2B−σ(B)>0 the condition 0<E(N)<R is exactly

    σ(B)/(d+1) < R < σ(B)/d.

One may choose a deficient inner B=Hq^b, with any exponent and any number of core prime bases, then seek a fresh prime R in this interval and test the single exact gap E=σ(B)−Rd. This is a constructive reduction, not evidence that such an odd weird example exists. Director supplied both the example and lemma; this note independently checks them.
