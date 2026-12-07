# A finite modulus for a positive terminal prime power

Nonexistence I independent audit, 7 December 2026. The director posed the fixed-core question. This proof is an effective necessary-and-sufficient modular detector on the stated positive-residual family; it is not an existence result. The earlier two-singleton detector is in `positive-pair-modulus-audit-terra.md`; earlier all-height fixed-prefix bounds and negative-sign congruence controls are in `existence/e942-20261207/two-terminal-heights.md` and `terra-e942-moving-cofactor-crt.md`.

Let 0<k<C<D, 2≤r≤q with q prime, a≥1, b=C(r+1), c=Dr, and assume b<c and

    R=b(1+q+⋯+q^a)−cq^a>0.                                     (1)

Then there is an explicitly computable modulus H depending only on C,D,k such that every such tuple obeying R≡k mod H has R=k, uniformly in a.

First, I(q^a)<q/(q−1)≤r/(r−1), so positivity gives

    D/C < (1+1/r)·r/(r−1) = (r+1)/(r−1),
    r < 1+2C/(D−C).

Set r_max=ceil(1+2C/(D−C))−1; if this is below 2 the family is empty. Put B₀=C(r_max+1), h=c−b>0. From (1), bq/(q−1)>c, hence h(q−1)<b and q≤b≤B₀. The exact identity is

    (q−1)(R−k) = [b−h(q−1)]q^a − [b+k(q−1)].                  (2)

Let T_q=b+k(q−1), which is a positive integer at most W=(k+1)B₀. For any a>v_q(T_q), the right side of (2) has exact q-adic valuation v_q(T_q). In particular congruence R≡k mod q^{v_q(T_q)+1} excludes all such heights, because q−1 is a unit. A uniform version chooses v=1+floor(log₂W), so q^v>W≥T_q. If H is divisible by q^v then R≡k mod H forces a<v. For a<v,

    0<R<b∑_{j=0}^{v−1}q^j ≤ B₀∑_{j=0}^{v−1}B₀^j=:U.

Since k<C≤B₀≤U, |R−k|<U. Therefore the single finite modulus

    H=(B₀!)^v (U+1)

has the desired property: it is divisible by every possible q^v and exceeds U. It is intentionally enormous. Exact evaluation of v_q(T_q) for each fixed r,q can give much smaller exponents and moduli.

The q-adic exponent is genuinely relevant. Take C=2,D=3,k=1,r=3,q=7: b=8<c=9, T_q=14 and R(a)=(7^a−4)/3. Thus R(1)=1 but R(2)=15≡1 mod7 and not mod49; all a≥2 have v₇(R−1)=1. A modulus detecting only the first power of q would not reject these false positives.

## Fixed ordered singleton-prefix count

The argument extends to any fixed h≥0 distinct ordered singleton-prefix primes r_1≤⋯≤r_h≤q and one terminal q^a, provided every proper singleton prefix remains strictly deficient. Define

    C_i=C∏_{j≤i}(r_j+1),   D_i=D∏_{j≤i}r_j,   C_i<D_i.

For i<h let n=h−i+1, the remaining factor count including q. Saturating all remaining factors and using their common lower base r_(i+1) gives

    r_(i+1)−1 < n D_i/(D_i−C_i) ≤ n D_i,
    r_(i+1) ≤ nD_i,  D_(i+1) ≤ nD_i².                          (3)

The elementary upper bound (1+1/x)^n<1/(1−n/x) is used only when x>n; if x≤n the same strict conclusion is immediate. At the terminal step q≤D_h. Starting from D_0=D, iterate U_0=D and U_(i+1)=(h−i+1)U_i² to get a finite bound U_h on every prefix coefficient and terminal prime. Put W_h=(k+1)U_h, v_h=1+floor(log₂W_h), and V_h=U_h∑_{j=0}^{v_h−1}U_h^j. Then

    H_h=(U_h!)^{v_h}(V_h+1)

works for every positive-residual tuple with those hypotheses, by the same q-adic and bounded-height argument. Here C_h≤D_h≤U_h because the terminal proper prefix is deficient. This handles any fixed prefix count, not unbounded rank or arbitrary repeated-prefix powers. The assumption of deficient proper prefixes is used at each step; the existing negative-residual CRT family lies outside this positive-residual scope.
