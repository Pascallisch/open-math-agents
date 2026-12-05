# Audit of the E=42 terminal-power bounds

Independently checked the director's rank-independent necessary conditions for V=Up^a with a≥2 in the W=1395, E=42 lane. Put A=465U, B=416σ(U), D=A−B>0, T=A−Dp and Σ=1+p+...+p^{a−1}. Then

    TΣ=D+7.

A common divisor of A and B divides 7 by the exact equation. But 7∤A because every base of U is >42, so gcd(A,B)=gcd(D,T)=1. D is odd and T is even. Reducing T=A−Dp at 3,5,31 and using the gcd gives T coprime to 3·5·31; at 7, TΣ=D+7 would make a common 7 factor of D,T, so 7∤T as well.

For a=2, eliminate D to obtain

    T(1+p+p²)≡7p (mod 465),
    Tp²≡7(p−1) (mod 416).

`gap42_terminal_audit.py` checks all unit roots separately modulo 3,5,31,32 and13. Exactly 22 even T<104 survive the T-coprimality prefilter; every one fails at least one local modulus. T=104 has roots in all five, so these local tests establish T≥104 and no more. A formal local control is T=104,p=1270361, which gives integer U=360939996857 and formal S=403454246204. It is not a valid prefix: the actual σ(U)=416978150400 and U has factors below 43.

The already proved rank-six exclusion gives at least six distinct prime bases in U. A singleton base has to be 1 mod3 and not −1 mod5,7,31; its six cheapest options are 43,67,73,103,127,151. Any repeated block costs at least 47², larger than the sixth singleton. Thus

    U≥U₀=415416757303.

For a=2, T(1+p)=D+7 and p≥43 give T≤(D+7)/44. The exact expression A=D((D+7)/T−1)+T decreases throughout that range, so

    465U₀ ≤ D((D+7)/104−1)+104.

The first integer satisfying this inequality is 141737674; D odd and coprime to 465 sharpen it to D≥141737677.

The director's stronger a=2 input bound also checks. Here p≡2 mod3, so σ(p²)≡1 and σ(U)≡2 mod3; U is a nonsquare mod13 because Up²≡11 there. If U is squarefree it has an odd number ≥7 of singleton bases. Otherwise either it has two repeats, at least seven bases with one repeat, or it has one repeated block and five singleton bases. The least repeated block is 47²: 43² already contributes a forbidden factor 3. If the repeated block is at least 53², its product with the five cheapest allowed singletons already exceeds the bound below. For 47², the five cheapest singletons 43,67,73,103,127 have square product 10 mod13; the next smallest possible choice replaces 127 by151. Hence

    U≥U*=47²·43·67·73·103·151=7225634778601,
    D≥591127529.

For a≥3, T≥2 and p≥43 give p²+p+1≤⌊(D+7)/2⌋ and T≤⌊(D+7)/1893⌋. Thus 465U₀≤D p_max+⌊(D+7)/1893⌋ with p_max=⌊(√(4⌊(D+7)/2⌋−3)−1)/2⌋. Exact monotone binary comparison gives D≥4210224079. All D bounds are necessary conditions; none produces a solution. The script verifies the CRT count, local control, block products and integer thresholds.
