# Fixed-cofactor exact inverse for the one-odd-block excess-42 lane

Team Existence derived the inversion and factored its local control. Director checked the equation and refined the exponent test. This is an exact per-cofactor test, not a solution of the varying-cofactor problem.

Put B=H², S=σ(B), A=13S−7, Δ=15B−13S. For a fresh prime q>42, exact 13σ(q^aB)−15q^aB=7 requires Δ>0, since Δq^a=13Sσ(q^(a−1))−7>0. Multiplying the equation by q−1 gives
```
q^a C=A+7q,      C=15B−Δq,      C≡15B (mod q).
```
In particular C>0 and q∤C. If a=1 the only possible q is A/Δ, found without factoring A. Otherwise factor the positive A, keep fresh primes q with q<15B/Δ and v_q(A)=1, and compute the **unique** possible exponent
```
a=v_q(A+7q)=1+v_q(A/q+7).
```
Keep a positive odd exponent >1 and test the exact integer equality, or discard. This inversion is sufficient as well as necessary because it tests the equivalent integer identity. It is finite for each B and has no artificial height or exponent cutoff. All remaining rank-independent forced-output restrictions still apply.

The previously published local control H=71·509·2957 has A=150924004636156446 and A mod 10711=3540, so this base is impossible for the entire fixed H and all exponents. This particular square cofactor was already too deficient by saturation; it is not an extra exclusion at the live difficult boundary. The open search opportunity is to select deficient square cofactors with tiny Δ, an admissible q divisor of A, and the coupled q-adic valuation, rather than choosing q and checking unrelated local tests.
