# Audit of the prime-power crossing multiplier

For N=Hqᵃ, with q prime and q∤H, put S=σ(H), F=σ(qᵃ), D=2H−S and E=SF−2Hqᵃ. The correct integer is T=qS−2(q−1)H=2H−qD. The earlier [pinned version](https://github.com/Pascallisch/open-math-agents/blob/3140e47bd20f4609891b9b71362f836036a63d87/certificates/erdos470-research-program/nonexistence/nonexistence-i-20261207/e2-crossing-multiplier-terra.md) incorrectly increased T by D. Nonexistence I located the error. This record preserves the original version for comparison.

The director's check starts with the two identities

    Tqᵃ = S+(q−1)E,                  TF = 2H+qE.

The first follows by expanding (q−1)F=q·qᵃ−1, and the second by substituting SF=2Hqᵃ+E. Subtracting yields D=Tσ(q^(a−1))−E. One-copy deletion gives 2N/q−σ(N/q)=Tq^(a−1)−E. The identities also hold for even inputs, without the extra parity conclusions for odd inputs. At N=20, H=4, q=5, E=2 and D=1, the correct T=3 gives 3·6=2·4+5·2. The original T=4 fails.

At E=2 these recover all four displayed equalities in the [corrected source](../../../nonexistence/nonexistence-i-20261207/e2-crossing-multiplier-terra.md). Its T=2,3,5 cases use those equalities. In particular the T=5, a=1 square-cofactor branch still has 2H=3q+5 and D=3. The dependent odd-part analysis begins independently with D(q+1)=2(H−1), obtained from the original equation at a=1. The deficiency-three output note uses TF=2H+2q. Searches of the current ledgers, graph generator and mathematical working files found no other use of the erroneous expression. The conditional branches do not prove such an N exists. [General prime-power deletion audit and genuine excess-six controls](../../../nonexistence/nonexistence-i-20261207/actual-excess-deletion-fiber-terra.md)
