# Fixed small terminal for a moving fourth power and square

Internal construction and independent replay. This continues the team's trap seed and the mixed fourth-power/square work; the trap seed factorization is inherited from the earlier physical-seed ledger. No exact E942 solution or weirdness certificate is claimed.

The certified fresh prime s=345874484812231 is relatively small compared with the required new repeated bases. Its actual prefix Hs is deficient and passes gcd(Hs,σ(H)(s+1))=gcd(σ(H)(s+1),105·157)=1. In particular the earlier minimal square-base prime is inadmissible as a terminal; this is a separate chosen terminal, not a claim of global minimality.

Set A=104σ(H)(s+1), B=105Hs, d=B−A>0. The exact equality for Q=Hs p⁴q², with fresh primes p,q, is

    C=A(1+p+p²+p³+p⁴),  h=Bp⁴−C,
    hq²−C(q+1)+157=0.                                (1)

Because C>157, any positive q satisfying (1) has h>0 and hence

    p > A/d = 1285547300695615157949549160 + (positive fraction).

Reducing (1) mod q yields q | C−157. More completely the discriminant

    Δ(p) = C² + 4(Bp⁴−C)(C−157)                     (2)

must be a nonnegative perfect square and q=(C+√Δ)/(2h) must be a fresh prime. Conversely, (1) with genuine distinct primes and all support requirements is exactly the original equation, not a formal sigma residual. As an independent necessary input constraint, the target mod 13 gives (p²q)²≡9 mod 13, or p²q≡±3 mod 13. Prime p≡1 and q≡2 mod3 are required for this two-repeat shape and chosen s.

The curve y²=Δ(p) has genus 3. Indeed A≡157≡3 and B≡0 mod7, giving

    Δ(p) ≡ Φ5(p)(Φ5(p)+1) mod7,
    Φ5(p)=p⁴+p³+p²+p+1.

The replay checks that each quartic is squarefree mod7; they are coprime because they differ by one. Thus Δ is a squarefree degree-eight integer polynomial. Faltings' theorem gives only a theoretical finite set of rational p for this fixed s, and does not provide an effective list here. In particular this is neither a uniform theorem for varying s nor an elliptic-curve reduction.

A bounded arithmetic control takes p=2571094601391230315899098709, selected near 2A/d. Its Δ is not a square. The positive real q root has integer floor 2571094601391230315899097935; checking f(q)=hq²−C(q+1)+157 on both sides verifies the endpoint exactly. Therefore this particular certified (s,p) admits no integer q.

As an independent physical crossing control, take q=2571094601391230315899096481, below that root. The replay certifies each of s,p,q prime by Pocklington with witness 2, verifies distinctness and freshness, computes every actual sigma factor, and gives

    gcd(Q,σ(Q)) = 1,  gcd(σ(Q),105·157) = 1,
    gcd(315Q,σ(315Q)) = 3,
    104σ(Q)−105Q−157 =
      771494128885718336003129788316351676903896576644212496802508508848465834267373671702940160049489749070367035926295231079894270808394317103062690683840947995893845518674476042278532,
    σ(315Q)−630Q =
      4628964773314310016018778729898110061423379459865274980815051053090795005604242030217640960296938494422202215557771386479365624850365902618376144103045687975363073112046856253672134.

The final value is the true excess of 315Q and exceeds 942. The three-input construction and genus certificate do not assert that this excess is inaccessible.
