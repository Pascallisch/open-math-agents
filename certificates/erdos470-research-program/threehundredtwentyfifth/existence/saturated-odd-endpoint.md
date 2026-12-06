# A factor-free saturated odd endpoint

In the R324 setting, let N=Bq^b r^a, q<r fresh odd primes, a,b≥3, S=σ(B), d=2B−S>0, X=q^b, A=dq−2B>0, K=2B(q−1), and D=(AX+S)/(q−1)>0. For signed excess E assume D+E>0 and the positive right-hand side of the R324 identity. Put R for the greatest odd integer below K/A, and J=K−AR>0. At the exceptional endpoint r=R, write P=1+R+⋯+R^(a−1) and V=S+(q−1)E. The identity is

    P(JX−SR)=AX+V.

The right side is (q−1)(D+E)>0. Hence both JX−SR and JP−A are positive. Consequently Z=ASR+JV=(JX−SR)(JP−A)>0 is necessary; if Z≤0 there is no solution under the hypotheses. When Z>0,

    X(P)=(SR·P+V)/(JP−A),     X′(P)=−Z/(JP−A)²<0.

Find the first admissible all-one repunit P* with a≥3 and JP*>A; if the exponent is required odd, advance the digit count by two. Every actual P is at least P*, giving the exact bound

    X ≤ floor((SR·P*+V)/(JP*−A)).

Only the finite geometric sequence X=q^b up to this bound needs checking. For each X, require JX>SR and divisibility by JX−SR; decode (AX+V)/(JX−SR) in base R and retain exactly all-one digits of the required length and parity. This handles r=R without factoring Z or scanning another prime. The input primality, freshness, exact divisor-sum equation and D+E hypotheses remain necessary checks; no witness is asserted. The bound may be numerically large but its geometric traversal has logarithmic length.

A signed actual arithmetic control shows that V need not be positive outside the |E|≤S sub-band. Let B=703=19·37, S=760, q=3, b=3, r=5, a=3. Then N=2372625, σ(N)=4742400, E=−2850, D=7562, D+E=4712>0. Here A=532, K=2812, R=5, J=152, X=27, P=31 and V=−4940; nevertheless

    (JX−SR)(JP−A)=304·4180=ASR+JV=1270720>0.

This control uses a general deficient B, not necessarily the special square-times-singleton B=m²p, and has |E|>S. It checks the algebra and sign handling, not a weird candidate.
