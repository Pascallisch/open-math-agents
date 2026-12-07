# Deficiency-three square: block signatures and cross-donors

7 December 2026. The director supplied the forced r≡1 mod3, e≡4 mod6 observation for the E2 singleton T=5 layer. This independently checks it and derives local signatures and a cross-block donor condition. The earlier Shnoudi odd-deficiency output criterion is cited in `literature/unitary-deficiency-characters.md`; the underlying character argument is reproduced below. No claim of a rank-independent nonexistence theorem is made. No rank sweep was run; the two explicit block factorizations below are small arithmetic controls. Independent review pending.

Assume H=z²>1 is odd, σ(H)=2H−3, 3∤H, and in the T=5 singleton layer additionally q=(2H−5)/3 is a fresh prime with H>q. The earlier crossing note gives q≡15 mod16; consequently q≠5 and 5∤H. In fact 3∤H also follows directly: otherwise 3|σ(H), contradicting gcd(H,σH)=gcd(H,3)=1. Since H≡1 mod24, S=σ(H)≡23 mod24 and gcd(H,S)=1. For every prime ℓ|S, ℓ≠2,3 and 2z²≡3 mod ℓ, so (6/ℓ)=1. Thus all output primes lie in the multiplicative subgroup C={1,5,19,23} mod24. This is exactly the cited Shnoudi criterion for odd deficiency 3.

Every input prime r has even exponent e. If r≡2 mod3 then σ(r^e)≡1 mod3. If r≡1 mod3 then σ(r^e)≡e+1 mod3: e≡2 mod6 is excluded because 3∤S; and S≡2 mod3 forces an odd number of input blocks with r≡1 mod3 and e≡4 mod6. This independently confirms the director's observation, including its parity strengthening.

All inputs are units modulo 24. As r²≡1 mod24 and e is even,

    σ(r^e)≡1+(e/2)(1+r) (mod 24).

Each whole-block output is itself in C, giving the following necessary, rank-independent exponent signatures:

| r mod 24 | permitted e |
|---|---|
| 1 | e≡0,4,18,22 mod24 |
| 5 | e≡0,6 mod8 |
| 7 | e≡0 mod6 |
| 11 | e≡0 mod4 |
| 13 | e≡0,4,6,10 mod12 |
| 17 | e≡0,2 mod8 |
| 19 | e≡0,10 mod12 |
| 23 | e even |

In particular a forced r≡1 mod3, e≡4 mod6 cannot be 7 mod24. If r≡1 mod24 its e is 4 or 22 mod24; if r≡13 mod24 its e is 4 or 10 mod12; if r≡19 mod24 its e is 10 mod12.

For every r≡2 mod3 dividing H with exact exponent e, the actual same-H equation further gives

    σ(H/r^e) ≡ σ(H) ≡ −3 (mod r),
    (σ(H/r^e)/r)=(−3/r)=−1.

Hence some output prime ℓ, necessarily odd and in C, occurs to odd valuation in a **different** input block's output σ(H/r^e), with (ℓ/r)=−1. The congruence uses σ(r^e)≡1 mod r. Different r may share the same donor; if no r≡2 mod3 occurs, this condition is vacuous. The signature table and donor conditions do not establish a contradiction.

## Literal local control and limitation

The prime block σ(13⁴)=30941 is prime and ≡5 mod24, so the forced r=13,e=4 layer survives the full individual-output character condition. More substantially,

    H₀=13⁴·37⁶=73279711967449,
    σ(H₀)=30941·71·37140797=81591311398367,
    gcd(H₀,σ(H₀))=1,  2H₀−σ(H₀)=64968112536531.

Each output factor is prime and in C; σ(H₀)≡23 mod24, 3,5∤H₀, and the forced exponent condition holds. Its formal q=(2H₀−5)/3=48853141311631=41·1191540031991 is composite. This is an actual two-block square simultaneously satisfying the local coprimality, output and residue filters, but its deficiency is not 3 and it is not an E2 witness. Thus no contradiction can be inferred from those filters alone.

The local literature ledger does not identify a theorem excluding all odd squares of deficiency 3. Published odd deficient-perfect classifications require different hypotheses, and `literature/two-row-independent-attack.md` excludes deficiency 3 only in its distinct q²-extension window. No such result is transferred here. An OpenAlex title-level query was inconclusive; this is not an exhaustive literature search or a novelty claim.

## Constraints shared by all odd singleton multipliers

Let N=qH be any odd E2 input with H=z²>1; no dominance assumption. Put D=2H−σ(H)=T−2, an odd positive integer. The exact singleton deletion gives

    D(q+1)=2(H−1),   z²≡1 mod D,   q≡15 mod16,
    gcd(H,D)=gcd(D,σ(H))=1,         σ(H)≡2 mod D.

The mod16 assertion follows because every odd square is 1 mod8 and D is odd. The gcd assertions use gcd(N,σN)=1; specifically gcd(H,D)=gcd(H,σH)=1, and σH is odd. Every ℓ|σH is therefore unramified for 2D and satisfies (2D/ℓ)=1: modulo ℓ the deficiency equation gives 2z²≡D. For odd D, z²≡1 mod D also assigns each full prime power of D entirely to one of z−1,z+1. These statements hold across all odd singleton multipliers, including D=1, and need no unit-digit coverage.

For a general prime-power block with square cofactor, 2H=TF−2q instead gives the simultaneous congruence TF≡2(q+1) mod16, alongside (2T/q)=1 and q∤T. The T=3 specialization was analyzed in `e2-crossing-multiplier-terra.md`. No global contradiction follows from these congruences alone.
