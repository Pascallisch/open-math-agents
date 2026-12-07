# Audit: quartic S-part bounds for a moving singleton

Independent mathematical audit, 2026-12-07. The quadratic and quartic strengthening is the director's; the cited theorem is Bugeaud–Evertse–Győry's. This is an ineffective necessary condition for exact E942 solutions, not a witness, an exclusion of all solutions, or Dot approval.

Assume 104 sigma(Q)=105Q+157, Q=Hs with s a prime exactly to height 1, 317⁴ and 953² exactly dividing H, and κ=105H−104 sigma(H)>0 fixed. Write p^e exactly dividing H, u=p^e, S_p=sigma(u), H=uR, and

    K_p=104p sigma(Q/u)−105(p−1)Q/u.

The director's exact identity holds:

    u S_p K_p = 105Q+157p^(e+1)
              = f_p(s),
    f_p(X)=κ X²+(κ+157)X+157p^(e+1).

One direct check writes K_p=D_p(s+1)+105(p−1)R with S_p D_p=105R−pκ, then substitutes 105H=κ(s+1)+157. The case (p,e)=(317,4) and (953,2) gives the difference

    f_953(X)−f_317(X)=157(953³−317⁵)=−502433421874260=:Δ.

Consequently gcd(K_317,K_953) divides the fixed nonzero integer Δ because K_p divides f_p(s).

For κ=1 or 19, both quadratic discriminants are negative, so both are separable. In fact, for any fixed κ coprime to 317·953 the discriminant is nonzero: otherwise (κ+157)²=4κ·157·p^(e+1), whose p-adic valuation is odd on the right and even on the left, since e+1 is 5 or 3. The polynomials have no common root because their difference Δ is nonzero. Therefore f_317 f_953 is an integral degree-four polynomial without multiple zeros.

Published input: Y. Bugeaud, J.-H. Evertse and K. Győry, “S-parts of values of univariate polynomials, binary forms and decomposable forms at integral points,” Acta Arithmetica 184 (2018), Theorem 2.1(i), DOI https://doi.org/10.4064/aa170828-7-3; author preprint https://arxiv.org/pdf/1708.08290 . The theorem states that for fixed finite nonempty S, f in Z[X] of degree n>=2 without multiple zeros, and every δ>0, [f(x)]_S ≪_{f,S,δ} |f(x)|^(1/n+δ), for all integer x with f(x) nonzero. The implied constant is ineffective. Empty S is immediate.

Because f_p(s) is positive and comparable to s² for fixed κ, the quadratic theorem yields, for any ε>0,

    [K_p]_(S-complement) ≫_{κ,S,ε} s^(1−ε),  p=317,953.

For the separable quartic f=f_317 f_953, f(s) is comparable to s⁴ and its S-part is O(s^(1+ε)), after rescaling the theorem's arbitrary δ. The two integer denominators p^e S_p are fixed. Thus

    [K_317 K_953]_(S-complement) ≫_{κ,S,ε} s^(3−ε).

Since gcd(K_317,K_953) divides the fixed Δ, deleting its square changes the outside part by at most Δ². The same bound s^(3−ε) therefore holds for [K_317 K_953/gcd(K_317,K_953)²]_(S-complement). Constants can depend on κ,S,ε and are ineffective. The theorem applies with κ fixed; no uniformity as κ varies is claimed.
