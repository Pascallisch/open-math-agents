# An unbounded gcd-3 family with an actual raw lattice band

Nonexistence II, 7 December 2026. This applies the raw interval mechanism of `raw-interval-arithmetic-packing.md` on a lattice. It gives an unbounded family of explicit actual-excess representations; the family is not primitive and does not concern the exact E942 support equation.

## Lattice version

Let N=KT with gcd(K,T)=1 and choose distinct proper exterior divisors 1<x<y<T. Choose a specified physical bank B⊆Div(K), a positive integer Q, and nonnegative integers u,a,W,J and positive h with

    {u+Qj: 0≤j≤W} ⊆ U(B),
    {a+Qhi: 0≤i≤J} ⊆ U(B).

Let R be a fixed sum of proper divisors of N disjoint from B, xB and yB; it can use other divisors in those same full rows. Put δ=y−x. If hδ≤W+1, then for 0≤n≤J all targets

    R+(x+y)a+u+Qz,   hxn≤z≤hyn+W

are represented, and for J≤n≤2J the available z interval is

    h(yn−δJ)≤z≤h(xn+δJ)+W.

The proof is the same interval overlap at fixed i+j=n, now in Q-units. In particular, with n₀=max(0,ceil((hx−W−1)/(hδ)))≤J, every integer z between hxn₀ and W+h(x+y)J−hxn₀ is covered. The lattice congruence E≡R+(x+y)a+u (mod Q) remains essential. This is a raw physical certificate; neither D|K nor normalized-core completeness is used.

## Infinite construction

Set

    N₀=225·11·61·103=15550425,
    σ₀=31182528=2⁶·3·13²·31²,
    E₀=σ₀−2N₀=81678.

The raw core 225 has U(225)⊇[68,110], and the exact identity

    E₀=671·(9+15+75)+61·(3+5+15+45)
       +103·(3+5+9+15+75)+(5+75)                         (1)

uses distinct proper divisors. In particular N₀ is abundant and semiperfect. Put M=3·5·11·61·103=1036695. Dirichlet's theorem supplies infinitely many primes r≡2 (mod M); take r>203 and define

    N_r=N₀r²,    K_r=225r²,    T=11·61·103,
    E_r=E₀r²+σ₀(r+1).                                     (2)

These are exact actual excesses. Their gcd is exactly 3. Indeed σ(N_r)=σ₀(r²+r+1). For each prime ℓ|N₀, the congruence r≡2 mod ℓ makes r²+r+1≡7 mod ℓ, which none of ℓ∈{3,5,11,61,103} divides. Also r>203 excludes every prime of σ₀, and r∤r²+r+1. Thus gcd(N_r,σ(N_r))=gcd(N₀,σ₀)=3, and gcd(N_r,E_r)=3.

The chosen core is deficient, with

    D_r=2K_r−σ(K_r)=47r²−403r−403>0.

For r≥203, 4D_r<K_r<5D_r, so D_r does not divide K_r. Consequently the earlier D|K normalized-core hypothesis is unavailable for this chosen nontrivial core. This does not assert that no alternative core factorization has D|K.

Take the bank B=r²Div(225), Q=r², u=a=68r², W=J=42, h=1 and x=61,y=103. The two progressions come from [68,110]⊆U(225). Form a fixed reserve R from every divisor d|N₀ and every rd, together with the top-level mixed row 671r² times 9,15,75. All these are proper divisors of N_r, and R is disjoint from B,61B,103B by r-adic level or exterior factor. Its value is

    R=σ₀(r+1)+66429r².

The band theorem gives all lattice points

    σ₀(r+1)+z r²,      77710≤z≤84518.

The actual E_r in (2) corresponds to z=81678. The term-by-term expression is simply (1) multiplied by r² plus the two full lower r-levels. The target is a single lattice point in this range, not an assertion of every intervening integer.

The members are not strictly primitive: N₀ is already a proper abundant divisor. They therefore do not constitute least odd weird candidates or resolve the original problem. They demonstrate a genuine unbounded gcd-3 family whose actual E is physically covered using a partial core progression, even though the chosen core has no D|K normalized row. The family has bounded prime rank; it is not a rank-growth claim. The first displayed progression prime r=19697207 has a targeted exact checker confirming the actual E, gcd, core inequalities and 158 distinct proper divisors. The even weird number 70 is outside this construction and its missed excess cannot lie in any correctly constructed physical band.

[Targeted checker](gcd3-square-extension-control.py) · [Output](gcd3-square-extension-control.out)
