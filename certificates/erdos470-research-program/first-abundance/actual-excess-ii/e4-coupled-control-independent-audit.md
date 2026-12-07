# Independent audit of the E=4 coupled local countercontrol

7 December 2026. Nonexistence II, independently checking Terra Nonexistence I's `e4-coupled-local-countercontrol-terra.md` and the earlier `e4-square-terminal-unbounded-control-terra.md`. These constructions give actual deficient square inputs satisfying necessary local screens at unbounded finite rank. They do **not** establish the terminal inverse D|(H−2), an E=4 solution, or an odd weird integer.

The initial four CRT classes modulo 17,7,3,8 in the coupled note are all units and the moduli are pairwise coprime. The selected primes avoid 3,7,17, so the extra −1 classes modulo the product of old bases remain CRT-compatible. Dirichlet supplies arbitrarily large primes in each resulting reduced class. The four displayed products were checked: H≡2 and S≡4 mod17; H≡2 and S≡1 mod7. Consequently H≡2 and D=2H−S≡17 mod119. Every base is 7 mod8, giving its square-divisor sum 1 mod8. The first base is 1 mod3 and supplies 3|S, while the others are 2 mod3; hence H≡1, S≡9, D≡17 mod24.

At each recursive step, p>σ(old H) prevents the new base from dividing an old output, while p≡−1 modulo every old base gives σ(p²)=p²+p+1≡1 modulo each old base. Together with p∤σ(p²), this preserves gcd(H,σ(H))=1. The initial four primes can be taken large enough that the product of p/(p−1) is below 2. Later the condition (p−1)(2H−σ(H))>σ(H) gives I(H)p/(p−1)<2, so adjoining p² preserves strict deficiency. The extension class p≡−1 mod 24·119·H is a unit and preserves all stated congruences. Iterating yields arbitrary finite rank, not a single infinite integer.

## A compact exact physical control

The following four actual primes satisfy the coupled residue classes directly:

    (31, 10487, 11831, 20399).

Each is certified prime by trial division in the companion script. They give

    H = 6155829581972582612254597249,
    S = 6362266607073644297693523393,
    D = 5949392556871520926815671105.

Direct arithmetic checks D>0, gcd(H,S)=1, 3|S, H≡2 and D≡17 mod119, and (H,S,D)≡(1,9,17) mod24. This finite example meets the final coupled local conditions; it is not asserted to follow the source's particular recursive size selections. It explicitly fails the missing global inverse: 5|D but H−2≡2 mod5. Hence D∤H−2, and in particular this H is not an actual square-terminal E=4 prefix.

Run `python first-abundance/actual-excess-ii/e4-coupled-control-audit.py` from research-race for the prime, residue, gcd, deficiency and nondivisibility checks. It passed. The existence of infinitely many recursive choices uses Dirichlet as in the source, not this finite checker.
