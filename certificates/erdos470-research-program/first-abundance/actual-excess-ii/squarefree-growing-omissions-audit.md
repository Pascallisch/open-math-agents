# High-2-adic growing omissions: independent audit

7 December 2026. The director proposed this specialization of the existing omitted-block exact-excess theorem `nonexistence/omitted-prime-block-equality.md`. The latter is already graph node `omitted-block-equality`; it also contains a general multiple-omission multiplier bound. I did not find the present high-2-adic squarefree growing-omission specialization in the graph. Broader literature priority has not been checked.

Let N=p₁⋯p_h be odd, squarefree, strictly primitive abundant, with p₁<⋯<p_h and h≥4. Write E=σ(N)−2N>0 and assume

    N≡−1 (mod 2^(h−1)).                                    (1)

Since σ(N)=∏(p_i+1) is divisible by 2^h, (1) gives E≡2 mod 2^h. This condition is necessary when E=2; it is not sufficient by itself.

Take j≤h−1, P_j=∏_(i≤j)p_i, choose any marked prime p* among the other h−j primes, and put C=N/(p*P_j). If P_j≤2^(h−1) and

    σ(N)≡2 (mod r) for every prime r|C,                      (2)

then E=2. Indeed the retained congruences imply C|(E−2) because C|N. C is odd, so CRT with E≡2 mod 2^h gives 2^h C|(E−2). Strict deficiency after deleting p* gives 0<E<σ(N/p*)<2N/p*=2CP_j≤2^h C. As 0<2<2^h C even when C=1, the only possible multiple is E−2=0. The congruences on all j+1 omitted primes then follow. The conclusion is conditional on the retained tests, not a proof that they hold.

Such a j grows with h without an additional assumption on the primes. Set P₀=1. For 0≤i≤h−1 the proper divisor P_i is deficient, so σ(P_i)≤2P_i−1, and abundance gives

    (1−1/(p_(i+1)+1))^(h−i)
      ≤ ∏_(r|N/P_i) r/(r+1)
      = I(P_i)/I(N) < 1−1/(2P_i).

Bernoulli's inequality yields p_(i+1)+1<2(h−i)P_i. Hence P_(i+1)<2h P_i² and induction gives

    P_j < (2h)^(2^j−1) for j≥1.                             (3)

Thus choose the largest j≤h−1 satisfying (2h)^(2^j−1)≤2^(h−1). It is at least one for h≥4, since 2h≤2^(h−1), and tends to infinity with h (roughly log₂h−log₂log₂h). Both inequalities used above are strict in the indicated directions. The case C=1 is permitted: (2) is empty but the deletion and 2-adic bounds still force E=2.

## Physical scope control

N=3·5·7·11·373=430815 is strictly primitive squarefree abundant, with σ(N)=861696, E=66 and h=5. It satisfies N≡−1 mod16 and E≡2 mod32 but does not have E=2. Its five maximal-deletion deficiencies are 71786,28710,15378,6522,6. With j=1 and p*=373, C=5·7·11=385; E−2=64 is coprime to C, so all retained prime congruences fail. Thus the 2-adic prerequisite cannot replace the retained tests. `squarefree-growing-omissions-audit.py` checks this control and the formula for a sample of h values; the growth proof above is symbolic.
