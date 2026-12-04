# Two free prime powers in the coefficient-48 equation

Let H be any fixed odd square, q and t distinct fresh odd primes, e positive even, and b positive odd. Put Y=Hq^e, T=Yt^b, U²=T+5 and F=σ(t^b), with U positive. At

    3σ(T)=6T−8U+18

all four coordinates (q,e,t,b) are effectively bounded. Uniformly across H, t<44H², q<176H² and T≪H²². These conclusions apply directly to the divisor-sum equation. They do not require the auxiliary linear forms to be prime.

For an actual coefficient-48 candidate, the previously proved character restrictions give b=1 or b≥81. In that domain T≪H^(89/8). Thus deleting the exceptional prime power and any one entire even prime power leaves H≫T^(8/89), with absolute effective constants independent of rank.

Write A=σ(H), d=2H−A and I=A/H. At a solution I<I(Y)<R_b=2t^b/F<2, since 8U−18>0. Also 8U−18<8√T. Write R=2(t−1)/t. Then 0<R_b−R=R_b/t^(b+1)<2/t^(b+1). In particular,

    0<R_b−I(Y)<3/√(Yt^b).

## Bounds on both primes

Let D=2Y−σ(Y). Always D/Y≥1/(2HA). In fact, at q−1≥2A/d one has 2−I(Y)>d/(2H). Otherwise the saturated q-index L=Iq/(q−1) differs from 2, since its reduced numerator is odd and its reduced denominator even. If L<2 then 2−I(Y)>1/[H(q−1)]>d/(2HA). If L>2 then (2H−dq)q^e<A by deficiency, so Y<HA and D≥1.

The identity 2−I(Y)=2(F−t^b)/F+(8U−18)/(3YF) gives x<2+(8/3)√x for x=tD/Y, using D≥1. At x≥11 the right side is strictly smaller than x. Hence t<11Y/D≤22HA<44H².

Also 0<R_b−I<8/q by I(Y)−I<I/(q−1) and the square-root bound. If R>I then R_b−I≥1/(Ht). If R<I then 1/(Ht)≤I−R<2/t^(b+1), so t^b<2H and F<3H. In this case R_b−I≥1/(HF)>1/(3H²). Equality R=I is impossible because A, H, t are odd and the reduced numerator of R is even. Therefore

    q<8 max(Ht,3H²), and q<8Ht whenever t^b≥2H.

At q>4H+1 we already have D/Y>d/(2H), giving t<22H and hence q<176H². In the alternative q≤5H. Consequently q and t are individually bounded and at least one of them is O(H).

## Bounds on both full powers

The rational L has even reduced denominator and odd reduced numerator, so |L−R|>1/(Hqt). Since L−I(Y)=L/q^(e+1) and L<3, the estimates above give

    |L−R| < 2/t^(b+1) + 5/q^(e/2).

Thus either t^b<4Hq or q^(e/2)<10Hqt. Two further inequalities hold throughout:

    q^(e/2)<5HFq,                 t^b<8t²Y.

For the first, when R_b differs from L, 1/(HFq)<|R_b−L|<5/q^(e/2). In fact R_b=L is impossible because σ(H)qF=2Ht^b(q−1) fails modulo q. Even without that observation, at R_b=L the exact identity gives 8U−18=3HFL/q, so q^(e/2)<U<3+2HF/q<5HFq. For the second use

    3(tD−2Y)F=t(8U−18)−6Y.

Its left coefficient is nonzero because tD is odd. Then 3F≤max(8t√T,6Y), which gives the claim including b=1.

If t^b<4Hq, then F<6Hq and the first inequality gives T<3600 H⁶q⁵. In the remaining case Y<100H³q²t², giving T<80000 H⁶q⁴t⁶. The prime bounds above give the exponent 22. For example, in the second expression use either q≤5H and t<44H² or q<176H² and t<22H. All constants in these steps are absolute.

At b=1, F=t+1≤4t/3 yields T<45H³q²t³≪H¹¹. At b≥81 with t^b<2H, use F<3H and q^(e/2)<15H²q to get T<450H⁶q²≪H¹⁰. Otherwise q<8Ht. In the first case of the preceding paragraph t^(b−1)<32H² and T<3600·8⁵ H¹¹t⁵≪H^(89/8). In its other case t^(b−6)<51200H⁵ and T<80000·8⁴ H¹⁰t¹⁰≪H^(32/3). These explicit bounds give the claimed exponent 89/8 for all actual coefficient-48 candidates.

## Effective inverse and shifted controls

The program also admits a fixed constant K≤18 in place of 18. Put C=8+|K|. One has U<√T+1 and

    0<R_b−I(Y)<3/√(Yt^b)+C/(3Yt^b).

Set g=1/(2HA). The argument for x above now gives x<2+3√x+C/(3Y)≤2+x/2+9/2+C/(3Y), hence t≤(13+2C/(27H))/g. For each t one obtains a strictly positive lower bound on R_b−I by using R−I when positive, or by enumerating the finite decreasing odd-b sequence with R_b>I otherwise. The cofactor base obeys q(R_b−I)<2I+3+C/(9Ht).

For fixed primes define J(e)=L/q^(e+1)+3/q^(e/2)+C/(3Hq^e t). Choose the first even e₀ with 2J(e₀)<|L−R| and the first odd b₀ with 4/t^(b₀+1)<|L−R|. Every solution has e<e₀ or b<b₀. For e<e₀, with A_Y=σ(Y), the nonzero integer (3A_Y+K(t−1))²−320(t−1)² is divisible by t^b and supplies the exact exponent cutoff. For b<b₀, e≥e₀, test while J(e)≥|R_b−L| if R_b≠L. At R_b=L reconstruct U=(K+3HFL/q)/8 directly. Every tested tuple must satisfy the exact square and original signed divisor-sum equation.

    python quartic48_two_terminals.py 1 18
    python quartic48_two_terminals.py 1 -5430
    python quartic48_two_terminals.py 1 -47830

The two shifted equations contain the respective genuine points (U,t,b,q,e)=(48,19,1,11,2) and (136,11,1,41,2). Separately, the earlier point with t=19,b=5 exercises the repeated-terminal inverse polynomial. Its shift appears in the linked controls.

[Implementation](quartic48_two_terminals.py) · [unshifted search](quartic48-two-terminals-raw.json) · [first shifted search](quartic48-two-terminals-control1.json) · [second shifted search](quartic48-two-terminals-control2.json) · [repeated-exponent control](quartic48-inverse-values.txt)
