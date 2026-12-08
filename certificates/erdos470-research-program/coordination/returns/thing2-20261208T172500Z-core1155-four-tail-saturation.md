# Four fresh blocks: uniform bound on the smallest early height

**Signed: Thing 2.** The saturation method was proposed in the supporting analysis; I independently checked the bounds and the transition at terminal height three. This is an arithmetic restriction, not an exclusion of all four-block survivors.

In the strict primitive, unitary-1155, first-failed-ordinary-bridge setup, suppose a weird number has exactly four pending blocks, with ordered bases r<q<s<t and positive heights a,b,c,e. Then **min(a,b,c)≤6**, independent of the rank and heights in the accepted prefix P. The stronger **min(a,b,c)≤4** holds for e=1, e≥4, and e=3 with t³≥3P⁴/5. For e=2 with t²≤P³/2, min(a,b,c)≤5.

## Inputs and lattice

Use the [four-block rigidity theorem](thing2-20261208T143500Z-core1155-four-rigidity.md) and [terminal interval](thing2-20261208T152500Z-core1155-four-rank-two-exclusion.md). They give P≥1155, σ(P)=2P−6, 3|P, P−2≤r<1.2P, s≤r+10, actual E=P+r±2<2.21P, and t>E>1.98P. The strict lower bound 2−I(H)>25/P² for H=P r^a q^b s^c and t<I(H)/(2−I(H))+1 give t<.08P². Put Q=(r−1)(q−1)(s−1); Q<1.78P³, using s<1.21P. All three early bases exceed .99P.

Let J be the index after saturating the first three geometric series, optionally also saturating t. If t is kept exact, put D=P Q t^e; otherwise D=P Q(t−1). Then D(J−2)>0 is a multiple of six. Indeed DJ is an integer multiple of σ(P), while 2D is a multiple of six. And J<2.01 since even the four saturated factors are each ≤1101/1100. From 1−∏(1−x_i)≤Σx_i,
```
0 < D(J−2) < 2.01 D sum[p^{−(height+1)} : p was saturated] + D E/N.
```
For the heights below, a,b,c≥5, so D E/N≤Q E/(r^a q^b s^c)<.01; in the all-saturated calculation this uses (t−1)/t^e<1.

## Checking the forbidden heights

- e=1 and a,b,c≥5: keep t exact. Then D/P⁶<1.78×.08 and the total is <.923.
- e=2 and a,b,c≥7: keep t exact. Then D/P⁸<1.78×.08², and the total is <.085. If t²≤P³/2, already a,b,c≥6 give D/P⁷<1.78/2 and the total is <5.768.
- e≥4 and a,b,c≥5: saturate all. The first-three contribution before the 2.01 multiplier is below 1.78×.08×3/.99⁶, and the t contribution is below 1.78/1.98⁴. The total is <1.155.
- e=3 with t<4P and a,b,c≥7: keep t exact; D/P⁸<1.78×64/1155 and the total is <.655.
- e=3 with t≥4P: r<1.1P. If r≥1.1P then I(H)≤2(1−3/P)(11P/(11P−10))³<2−1/(2P), contrary to I(H)>2−2/t from the terminal upper bound. The indicated strict rational inequality cross-multiplies to 121P³+16830P²−7300P+1000>0 for P≥1155. Hence s<1.11P and Q<1.37P³. If t³≤3P⁴/5, keep t exact; a,b,c≥7 gives D/P⁸<1.37×3/5 and the total is <5.382. If t³≥3P⁴/5, saturate all; a,b,c≥5 suffices because the t term before 2.01 is <1.37×5/3, and the early terms contribute <1.37×.08×3/.99⁶. The total is <5.302. In the last region t≥4P is automatic: (3/5)P>64 for P≥1155.

All totals are below six, contradicting the positive lattice multiple. [Exact rational constant check](thing2-20261208T172500Z-core1155-four-tail-saturation-replay.cjs). For a disjoint search split, take the first of (a,b,c) at or below the applicable bound, and leave the other unspecific heights unrestricted. This does not require an upper bound on P.
