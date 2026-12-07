# Gap-six all-height reduction and independent local replay

Independent existence-lead audit, 2026-12-07. The all-height multiplier/cap and original local-support result are the director's; this note adds short mod-25 and mod-16 arguments. No E942 witness, full terminal search, or Dot approval is claimed. The two physical H and R bounds are those in terra-e942-gap6-quartic.md. The independent local calculations were made before consulting actual-excess-directive/angular/order/gap6-heights.py and agree with its surviving exponent sets.

Let A=104 sigma(H), B=105H, d=B−A>0, and suppose distinct fresh primes t,r,r+6 satisfy

    Q=H t^a r(r+6),  a>=2,  104 sigma(Q)=105Q+157.

If Ht^a were nondeficient, adding the two singleton factors would give excess greater than 157; hence Ht^a is deficient, and so is Ht². The prior exact square-boundary computation gives t>=y=floor(A/d)+2. Since the index of t^a is below t/(t−1)<=y/(y−1), the earlier saturation proof gives r<=R independently of a.

Set P=A(r+1)(r+7). Multiplying the true equation by t−1 gives

    t^a [tP−B(t−1)r(r+6)] = P+157(t−1).

The bracket is a positive integer, so t^a<=P+157(t−1). Both y exceed 314 and a>=2, giving 157(t−1)<t^a/2. Therefore

    y^a <= t^a < 2A(R+1)(R+7).

Exact integer comparison yields a<=7 on the trap and a<=14 on rank-14; the next power fails the strict bound in each case. No logarithmic approximation or terminal scan is used.

The independent replay evaluates the **full original F** modulo 25,27,64,13 at all unit residues of t,r,r+6. It obtains exactly the director's surviving sets:

    trap:   a in {2,3};
    rank14: a in {2,3,9,10,14}.

These are necessary only. The detailed pair counts are in the output; no global solution is asserted.

Two reductions can be checked without a full residue table. For a=6, modulo 5 the only possible base pair is t=3,r=1. On both seeds the two partial derivatives of F vanish modulo 5 at that pair, so all 25 lifts (t,r)=(3+5u,1+5v) have a constant value modulo 25. That value is 15 on the trap and 5 on rank-14, excluding a=6 on both. Also A=0 and B=1 mod 16 for rank-14. If 4|a and t,r are odd, F=0 mod16 would force

    r(r+6)=−157=3 (mod16),

but r(r+6) is 7 or 11 mod16. Thus every multiple-of-four height is excluded for rank-14, not only a=8,12. For both seeds, a modulo 20 in {0,4,11,15,16,19} is impossible modulo 5; this includes the simpler a=4 exclusion.

As an arithmetic control, the replay uses the real trial-proven fresh primes t=1091,r=1291,s=1297, recomputes the full sigma and the multiplier identity at heights 2 and 12, and verifies both gcd filters and F=0 mod105. Their true F and E are printed and positive, not equal to the target; these bases also lie below the analytic candidate range. The control does not witness any surviving exponent's global feasibility.
