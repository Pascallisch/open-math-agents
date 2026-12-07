# Primitive cyclotomic inputs and actual output budgets

7 December 2026. The director supplied the full-order forced-multiplicity theorem. This independently audits it and extends the count to multiple orders and finite output-valuation budgets. The forbidden-output criterion is in `general-deficiency-character-multiplicity-terra.md`; the director's earlier selected-order budget is in `general-output-order-index-terra.md`. Bang–Zsigmondy exceptional orders must be checked separately. No candidate or long computation was run; review pending.

Let g≥2, n,t,C≥1, z=C(g^n+1), H=z^{2t}, and suppose σ(H)=2H−D for odd positive D. The statements are conditional on this physical divisor-sum identity. Let F be a finite set of odd primes dividing 2n. Call ℓ∈F forbidden if (2D/ℓ)=−1, or if ℓ|D but ℓ∤z. In either case ℓ∤σ(H): the first is the unramified quadratic-character test; the second follows directly by reducing 2H−D modulo ℓ. This distinction preserves all ramified cases.

Let r be a primitive prime divisor of g^(2n)−1 with ord_r(g)=2n, assuming the relevant Bang–Zsigmondy exception is absent. Then r is odd, divides g^n+1, satisfies r>2n, and is 1 modulo every ℓ∈F. Write w=v_r(g^{r−1}−1). Since r∤n and (r−1)/(2n)<r, LTE gives the exact identity

    v_r(z)=v_r(C)+w.

The r-block of H has exponent 2t[v_r(C)+w]; reducing its geometric sum modulo each forbidden ℓ gives

    v_r(C)+w ≥ μ(t,F),
    μ(t,F)=min{u≥1: gcd(2tu+1,∏_{ℓ∈F}ℓ)=1}.             (1)

The minimum exists: u divisible by ∏F always works. For C=1 and μ≥A this forces r^A|g^{r−1}−1, with exact order 2n and no separate n-exception. For each fixed A, if every odd prime ≤2A−1 is inert for 2D and divides n, then t=1 gives μ≥A. CRT and Dirichlet give infinitely many prime D with all those inert conditions; this asserts no existence of a matching physical square. The wording matters: merely placing in n the small primes that happen to be inert is insufficient if an odd length <2A+1 has only split prime factors.

## Several orders, including primes in n or C

Let d be any selected distinct nonexceptional order with d|2n, d∤n, and every ℓ∈F dividing d. A primitive divisor r_d has order d, lies in g^n+1, and is 1 mod each ℓ∈F. Writing w_d=v_{r_d}(g^{r_d−1}−1), LTE gives

    v_{r_d}(z)=v_{r_d}(C)+v_{r_d}(n)+w_d.                 (2)

Here d is even, d/2|n and n/(d/2) is odd; r_d∤d/2 because r_d≡1 mod d. Therefore (1) transfers to each (2). Distinct orders give distinct primes. Outside r_d|nC, the input valuation equals w_d, so N selected orders yield at least

    N−ω(gcd(nC,g^n+1))

base-g primes of Wieferich order at least μ(t,F), interpreted as vacuous if negative. If n=2^a m with m odd and P=∏F divides m, choose d=2^(a+1)u for all P|u|m. There are τ(m/P) such orders before removing any Zsigmondy exceptions. The full-order d=2n never has the n-exception.

## Actual finite output-valuation budgets

The omission hypothesis can be weakened. For a fixed set F of odd primes dividing every selected d, write L_ℓ=v_ℓσ(H), allowing ℓ|D and ℓ|z. Let u_d=v_{r_d}(z). Because r_d≡1 modℓ, odd-prime LTE and multiplicativity yield, simultaneously,

    v_ℓσ(r_d^{2t u_d})=v_ℓ(2t u_d+1),
    ∑_d v_ℓ(2t u_d+1)≤L_ℓ.                              (3)

Fix A≥2 and suppose every 1≤u<A has cost c(u)=∑_{ℓ∈F}v_ℓ(2tu+1)≥c≥1. At most floor((∑L_ℓ)/c) selected primes can have u_d<A. Combining this with (2), at least

    N−ω(gcd(nC,g^n+1))−floor((∑_{ℓ∈F}L_ℓ)/c)          (4)

selected primes have w_d≥A. This is a rank-free actual-output bound; zero budgets recover the forbidden-output theorem. It does not control primes outside the selected primitive orders, and a nonpositive right side gives no assertion.

For instance, when D is odd and 1 or4 mod15, the primes 3,5 are forbidden. With t=C=1 and 15|n, μ(1,{3,5})=3: lengths 3 and 5 are forbidden, while length 7 is allowed. Thus a nonexceptional full-order r obeys r³|g^{r−1}−1. The small-prime conditions and the original σ identity are both essential; the criterion does not itself produce an example.
