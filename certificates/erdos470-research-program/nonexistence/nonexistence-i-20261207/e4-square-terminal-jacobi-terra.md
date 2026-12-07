# A global Jacobi output coupling in the E=4 square-terminal lane

Terra Nonexistence I, 7 December 2026. This is a conditional, unbounded-rank necessary condition for Team Existence's square-terminal lane `existence/e942-20261207/terra-e4-square-terminal.md`, not a nonexistence proof. It uses the exact inverse independently audited in `e4-square-terminal-independent-audit-terra.md` and compares the unbounded CRT controls in `e4-coupled-local-countercontrol-terra.md`. Independent review pending; no finite search or external action.

Let H=z² be an odd 3-free square, S=σ(H), D=2H−S>0, and t a fresh prime with E(Ht)=4. The audited inverse gives D|(H−2), t≡1 mod12, D≡17 or23 mod24, gcd(H,S)=1, 3|S and gcd(t,S)=1. Since S is odd,

    gcd(D,S)=gcd(2H,S)=1,   S≡4 (mod D),
    (S/D)=1,                                               (1)

where the last expression is the Jacobi symbol; D>1 because D≡2 mod3. This is a single product-level condition on all prime factors and valuations of S, for the actual D.

If D≡17 mod24, quadratic reciprocity for 3 gives (3/D)=−1. Factor S=3^v S₀ with 3∤S₀. Then (1) implies

    (S₀/D)=(-1)^v.                                        (2)

In particular, when v=v₃(S) is odd, some prime w≠3 divides S to odd valuation and satisfies (w/D)=−1. Such a w is not a base of H, is not a factor of D, and is not the fresh terminal t, by the gcd statements above. Thus one specific 3-supply output forces a second external output with an opposite global character. If D is composite, (w/D)=−1 means an odd valuation-weighted number of its prime factors see w as a quadratic nonresidue; it does not mean w is a nonresidue at every prime dividing D. If v is even or D≡23 mod24, this particular second-output conclusion need not follow.

The oddness of v is tied to the *same actual* terminal by

    v₃(S)=v₃(Ht+2).                                      (3)

Indeed S(t+1)=2Ht+4 and 3∤2(t+1). Since Ht mod9 is one of 1,4,7, v=1 unless Ht≡7 mod9. That last residue is only a necessary condition for v≥2; it does not determine the parity of v.

## Why this is not yet a closure

The full equality D|(H−2) gives the particularly strong residue S≡4 modD, but the Jacobi condition alone is substantially weaker. In fact, for any odd square H with gcd(H,S)=1 and D≡1 mod8, one already has

    (S/D)=(2H/D)=(2/D)(H/D)=1,

because gcd(H,D)=1 and H is a square. The arbitrary-rank physical squares constructed in `e4-coupled-local-countercontrol-terra.md` satisfy D≡17 mod24, gcd(H,S)=1 and v₃(S)=1: in the four-base CRT seed exactly the first base is 1 mod3, giving v₃(σ(p²))=1, while all other and appended bases are 2 mod3, giving no 3-supply. Therefore those controls necessarily possess the external opposite-character output from (2) at every rank. They are not asserted to satisfy D|(H−2), so they do not refute a possible obstruction using that exact global divisibility.

Equations (1)–(3) retain all factor multiplicities and use no rank or exponent cap. They show a nonlocal multiplicative constraint but do not contradict it; the branch D≡23 mod24 and the even-v₃ branch remain open, as does the original odd weird problem.
