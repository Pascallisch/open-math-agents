# Two explicit terminal-square local controls

7 December 2026. The director supplied both examples and the padding idea. This short independent check concerns congruence obstructions, not a primitive or exact-target construction. The general root criterion is audited in `terminal-square-local-root-audit.md`.

For M=19215=3²·5·7·61, σ(M)=38688, δ=258 and k=2034,

    δq²+σ(M)q+σ(M)−k = 6(43q+41)(q+149).

The two root numerator-denominator products 43·41 and 149 are coprime. Hence, for every modulus, one can choose a unit root at each prime power, combine them by CRT, and take arbitrarily large prime q. The proper divisor H=M/5=3843=3²·7·61 is deficient: σ(H)=6448<7686. M itself is abundant and gcd(M,σ(M))=3; this example cannot be turned globally coprime by coprime padding, because that 3 remains in both the enlarged integer and its divisor sum. The deficient H is not the terminal cofactor of Mq².

For M=15371=19·809, σ(M)=16200, δ=−14542 and k=2,

    δq²+σ(M)q+σ(M)−2 = −2(11q+7)(661q−1157).

The products 11·7 and 661·1157 are coprime. The same CRT/Dirichlet argument yields arbitrarily large fresh primes q for every modulus. For any such q≥2, Mq² is deficient: I(q²)≤7/4 and (16200/15371)(7/4)<2. Thus these are congruence controls, not actual excess-two solutions. The core has gcd(M,σ(M))=1.

To additionally enforce gcd(N,σ(N))=1, solve the unit-root problem modulo mM and choose q>σ(M). Then q∤Mσ(M). The polynomial congruence gives σ(M)σ(q²)≡2 mod M. Since M is odd, the product is a unit modulo M, so σ(q²) is a unit modulo M; therefore N=Mq² is globally coprime. It is not generally true that σ(q²)≡1 mod M. For example the prime q=167683 gives σ(q²)≡890 mod M, and modulo 19 this is 16. This root class need not be q≡−1.

Correction: the first version of this note and its readback incorrectly stated σ(q²)≡1 mod M. The director identified the error. The argument only needs the unit conclusion above. The original short checker verified the factorizations and core gcd/deficiency, but did not test the false congruence or the resulting enlarged N; the updated checker now verifies this explicit q and the correct unit argument.

For a finite sequence of extra even powers, starting with a globally coprime deficient T whose excess has the desired residue modulo m, choose the next prime p by

    p≡−1 (mod m·rad(T)),        p>σ(T),

and adjoin p^(2a) for any chosen positive a. Dirichlet gives arbitrarily large such p, and p>σ(T) makes it fresh. The even-height geometric sum is 1 modulo m·rad(T), as is p^(2a) modulo m. Consequently the excess congruence modulo m persists and no old prime divides the new factor's divisor sum. Also p∤σ(T), giving global gcd one. Deficiency persists: if d=2T−σ(T)≥1 then p−1≥σ(T) implies d(p−1)≥σ(T), and I(p^(2a))<p/(p−1), so I(Tp^(2a))<2. The number of padding steps is fixed in advance, while choices at each step may be arbitrarily large.

The earlier `nonexistence/primitive-congruences.md` supplies stronger abundant-side controls: strictly primitive odd abundant, globally coprime inputs with prescribed finite excess residues, and no need to inherit an abundant core. The 15371 family instead provides a deficient-side, fixed-core terminal-square and arbitrary finite even-height padding control. Neither family proves an exact target of 2.
