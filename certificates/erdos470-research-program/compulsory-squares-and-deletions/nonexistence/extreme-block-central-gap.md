# Extreme-block selection against a central deletion gap

Let N be an odd strictly primitive abundant integer, with positive excess E. For each exact prime-power block p^a∥N set P_p=p^a and H_p=N/P_p. Write P=p^a for a **smallest** block and Q=q^b for a **largest** block. Then

    s(H_p) > ((p−2)/p)H_p,           E < 2N/Q,                        (1)

where s(H)=σ(H)−H. The first inequality follows from I(N)>2 and I(p^a)<p/(p−1); the second follows from the one-prime deletion identity E<σ(N/q^b), and deficiency of N/q^b. Hence

    s(H_p)−E > H_p[(p−2)/p−2P/Q].                                    (2)

In particular, whenever Q/P≥2p/(p−2), one has E<s(H_p). Thus the mandatory central hole (s(H_p),H_p) of the complete H_p-divisor sumset cannot contain the true excess. This is a rank-independent, noncongruential conclusion obtained by choosing the deletion from the **full actual N**. If every unitary one-block deletion has the true excess in its central hole, the exact block sizes must instead satisfy Q/P<2p/(p−2)≤6.

There is an immediate semiperfection mechanism if the selected H_p has a genuine proper-divisor center. Suppose its proper-divisor sums contain [g,s(H_p)−g] and, for some c>2p/(p−2),

    Q≥cP,     g≤H_p[(p−2)/p−2/c],     E≥g.                             (3)

Then (2) gives E<s(H_p)−g, so the H_p proper divisors represent E. They are proper divisors of N, and their complement represents N. This applies at arbitrary rank and any exponents. A simple uniform version takes Q≥12P and g≤H_p/6: every such N is semiperfect unless E<g. It supplies a genuine noncongruential structural alternative, not a proof that the selected deletion always has a center or that E≥g.

## An actual countercontrol to the naive stronger step

The implication E<s(H_p) alone is not enough to represent E, even for an actual strictly primitive abundant semiperfect number and with Q≥12P. Take

    N=22365=3²·5·7·71,  σ(N)=44928,  E=198,
    P=5, Q=71,  H_p=4473=3²·7·71,  s(H_p)=3015.

The deletion deficiencies at 3,5,7,71 are respectively 1086,1458,774,6, so N is strictly primitive. Its proper-divisor omission

    198=3+7+9+15+21+35+45+63

proves semiperfection. Yet the complete H_p-divisors at most 198 are only 1,3,7,9,21,63,71, with total 175; consequently E is absent from the full H_p subset-sum set despite being strictly below s(H_p). Divisors carrying the deleted 5 block repair the omission. This is a concrete counterexample to replacing (3)'s full-center and lower-fringe conditions by E<s(H_p). The proper-center test on H_p is genuinely too weak here, rather than merely left unexamined.

A separate existing square control N=342225 has central holes at H_3=4225 and H_13=2025, while its minimum-block deletion H_5=13689 has s=8454>E=1983. It is primitive and semiperfect. Thus choosing a cofactor after seeing the full input can escape two genuine terminal central gaps, without showing that all low or middle subset-sum holes disappear.

`python -BI check-extreme-block-central-gap.py` independently checks both actual controls, all one-prime deficiencies, the extrema and inequalities, the omission and all eligible H_p coins. This mechanism uses the earlier deletion identity and represented-center results; the min/max-block comparison and the 22365 countercontrol are the present deductions. No odd weird number is exhibited.
