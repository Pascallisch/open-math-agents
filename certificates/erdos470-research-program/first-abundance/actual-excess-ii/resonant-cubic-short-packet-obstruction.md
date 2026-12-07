# Matched short-q packets fail in a resonant cubic-square region

Terra, 2026-12-07. This applies the physical short-packet criterion in `short-q-two-repair.md` to the director's resonant cubic-square family in `actual-excess-directive/angular/order/cubic-square-resonance.md`. The rational resonance and its exact polynomial C are the director's; no physical square cofactor is known. The conclusion is a limitation of a particular matched-row certificate, not an odd-weird existence or nonexistence result.

A short packet for N=Kq² has the form

    E=(q+1)t+q²δ,       t,δ ∈ U(K),                            (1)

using the same physical K subset at the 1 and q masks and an independent q²-row subset. Both digits are nonnegative. In any N=Kq²,

    E=σ(K)(q+1)−D_K q²,  D_K=2K−σ(K),
    E≡−D_K (mod q+1).                                        (2)

Thus, if 0<E<q², every (1) forces δ=0; it can exist only if q+1|E. This does not apply to unequal 1/q digits, which may represent E even when (1) fails.

## Conditional physical resonant family

Assume the D=3, λ=1, J=9 cubic-square resonance, with p≥37, q=3p²−4p−8 prime, and a coprime physical cofactor M satisfying

    2M=γ(3p−1),  σ(M)=γ(3p−4),  K=Mp³,  N=Kq²,
    E=γ C,  C=72p³−p²−297p−228,  γ>0.

Here γ is the actual gcd normalization in the source; for the square-cofactor branch it is odd, but the obstruction below does not need that parity. These equations imply

    D_K=γF,       F=p²+p+4,
    E>2M.

The latter follows since C>70p³>3p−1 for p≥37. Put Q₁=q+1=3p²−4p−7. An exact Bézout combination gives

    3F−Q₁=7p+19,
    49F−(7p−12)(3F−Q₁)=424,

so gcd(F,Q₁) divides 424. If additionally the **actual** E satisfies E<q² and Q₁|E, then (2) gives Q₁|γF, hence

    γ ≥ Q₁/gcd(F,Q₁) ≥ Q₁/424 > p²/212.                    (3)

But C>70p³ and q<3p², so E=γC<q² implies

    γ < 9p/70.                                                (4)

Inequalities (3) and (4) are incompatible for p≥37. Therefore every physical resonant candidate in this E<q² region defeats **every** matched short packet (1), regardless of the availability or completeness of its actual K digits. No assumption on rank is used. This rules out the packet as a universal conversion; it does not rule out representations E=x+qy by unequal physical subsets x,y∈U(K), nor representations in other rows.

For γ=1, the small-E condition is automatic throughout p≥37: q>2p², C<72p³ and 4p⁴>72p³, so E=C<q². In this special case there is a still shorter obstruction: D_K=F and 0<F<q+1, so q+1∤E. Realizing γ=1 requires an odd square M with σ(M)=2M−3 and p=(2M+1)/3, a separate open physical obligation.

For comparison, the known actual strictly primitive input N=342225=25·3⁴·13² does admit a short packet for its true E=1983, as checked in `short-q-two-repair.md`; it is not in this cubic resonant family. The source's prime pairs such as p=107,q=33911 are valid rational controls but do not supply a physical square cofactor. `cubic-resonant-short-packet-check.py` checks the identities, the inequalities after p=37+t, and three existing rational prime-pair controls. No finite list of such prime pairs is used as evidence of infinitude.
