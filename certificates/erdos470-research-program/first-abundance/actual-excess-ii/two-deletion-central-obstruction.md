# Two deletion inequalities do not force a one-core repair

Terra, 2026-12-07. The square N=342225 and its two central gaps were previously recorded in `nonexistence/extreme-block-central-gap.md`; this note gives a concise pure-row actual-E witness and an exact failure of the proposed deletion bridge. The earlier short q-packet appears in `short-q-two-repair.md`. This is a genuine strictly primitive semiperfect control, not an odd weird candidate.

Let N=M p^a q^b with p≠q and gcd(M,pq)=1 be strictly primitive abundant, with true E=σ(N)−2N. Put H_p=N/p^a=Mq^b and H_q=N/q^b=Mp^a. The two strict single-deletion deficiencies D_p=2N/p−σ(N/p)>0 and D_q=2N/q−σ(N/q)>0 give the exact identities

    E=σ(H_p)−pD_p=σ(H_q)−qD_q.                              (1)

Consequently E is a subset sum of Div(H_p) if and only if pD_p is, by complementing within the full H_p divisor set; similarly for q. The inequalities in (1) alone do not guarantee either membership.

At the actual N=342225=25·3⁴·13², M=25, E=1983>2M and both complete marked blocks 81 and 169 exceed M. All three prime deletions are strictly deficient. For p=3 and q=13,

    H_p=4225, σ(H_p)=5673, s(H_p)=1448, D_p=1230;
    H_q=2025, σ(H_q)=3751, s(H_q)=1726, D_q=136.

The true E lies in both open central gaps (1448,4225) and (1726,2025), so neither one-block core subset-sum set can contain it. The forced complementary numerators are 3D_p=3690 and 13D_q=1768, which lie in the same respective gaps and are likewise absent. This directly falsifies the proposed bridge “two strict deletions plus E>2M and both blocks larger than M force E into at least one deleted-block row.” No formal target or nominal deficiency is involved.

The full N nevertheless has an actual representation using only pure p and q masks:

    1983 = (3+135+675) + (325+845).

The first three divisors use p but not q, and the last two use q but not p; all five are distinct proper divisors of N. Thus the countercontrol does not rule out a synchronized unequal-row theorem. It shows that a proof must do more than select one of the two complete deleted cores.

A precise remaining physical intersection is obtained by putting T=U(M), X=U({p^i d:d|M,1≤i≤a}), and Y=U({q^j d:d|M,1≤j≤b}). These three coin families have distinct masks. A representation using no mixed pq divisor exists exactly when E∈T+X+Y. If both one-core tests fail, any such representation must use a nonzero X digit and a nonzero Y digit. This is an exact size-independent reduction, but the two positive deficits in (1) alone do not force the intersection. Mixed pq rows, omitted from this test, may provide further repairs.

For simultaneous central-gap failures one useful numerical constraint is available. If P=p^a≤Q=q^b and E lies in both central gaps, then E<MP and E>s(MQ), giving

    I(M)<(P+Q)/σ(Q).                                         (2)

Also E>s(MP) gives I(M)<2P/σ(P). These inequalities exclude the simultaneous-central-gap configuration when they fail, but do not assert subset-sum coverage outside those gaps. The control satisfies them: I(25)=31/25<250/183 and 31/25<162/121.

`two-deletion-central-control.py` verifies the actual factorization/excess, all strict deletions, both precise gaps and both deletion numerators, plus the five literal physical coins. No broad search is required for the counterexample.
