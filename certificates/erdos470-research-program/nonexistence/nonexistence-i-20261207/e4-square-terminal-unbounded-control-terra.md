# Unbounded-rank control for the E=4 square-terminal screens

Terra Nonexistence I, 7 December 2026. This continues the independent audit `e4-square-terminal-independent-audit-terra.md` of Team Existence's `existence/e942-20261207/terra-e4-square-terminal.md`. It exhibits an infinite family meeting several necessary screens, not a solution of the terminal inverse and not a counterexample to its full divisibility condition. The prime-extension idea is the standard CRT/Dirichlet construction used previously in `actual-excess-directive/angular/order/repeated-terminal-local-global.md`. Independent review pending.

For a genuine 3-free square terminal E=4 solution, the audit proved D≡17 or23 mod24 and t≡1 mod12. One may sharpen the joint classes:

    D≡17 (mod24)  ⇒  t≡13 (mod48),
    D≡23 (mod24)  ⇒  t≡1  (mod48).

Indeed H≡1 mod8, so H−2≡7 mod8. From t+1=2(H−2)/D, if D≡1 mod8 then (H−2)/D≡7 mod8 and t≡13 mod16; if D≡7 mod8 then the quotient is 1 mod8 and t≡1 mod16. Combine each with t≡1 mod3. These are necessary, not sufficient.

The conditions that H is a deficient 3-free odd square, gcd(H,σH)=1, 3|σH, D≡17 mod24, and the existence of a base 1 mod3 at exponent 2 mod6 do **not** by themselves bound its rank. Start with the second physical square from Team Existence's checked controls,

    H₀=(5·7·13·17·41·47)²,
    D₀=2H₀−σ(H₀)=58289246310353>0.

The exact replay confirms gcd(H₀,σH₀)=1, σ(H₀)≡9 mod24 and hence D₀≡17 mod24. The base 7 has exponent 2 and is 1 mod3.

Given any such H, Dirichlet's theorem gives arbitrarily large primes p≡−1 mod 24H. Choose p>σ(H) and (p−1)(2H−σH)>σH. Put H'=Hp². Then p is fresh and 3∤H', while

    σ(p²)=p²+p+1≡1 (mod 24H).

Thus every old base avoids the new block's output, the new base p avoids σ(H) by size, and p∤σ(p²). Hence gcd(H',σH')=1. Also σ(H')≡σ(H)≡9 mod24, while H'≡1 mod24, so D'=2H'−σ(H')≡17 mod24 and 3|σ(H'). The old base 7 remains at exponent 2. Finally,

    I(H') < I(H)·p/(p−1) < 2

by the chosen size inequality; so D'>0. Iteration yields such physical deficient squares at every larger finite rank.

The construction does not establish D'|(H'−2), and it does not impose the required quadratic-residue condition on each prime dividing D'. Indeed the initial H₀ itself fails that condition: 19237≡5 mod8 divides D₀. Thus the exact divisor condition and its full prime-factor character restrictions remain potential global obstructions. The family only shows that the coarser congruence, output-coprimality, local 3-supplier and deficiency screens cannot close this lane by themselves; no general E=4 result follows.
