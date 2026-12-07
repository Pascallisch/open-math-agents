# Certified E942 full-prefix residue countercontrols beyond five blocks

Internal existence-lead construction, 7 December 2026; independent review and Dot approval remain outstanding. These are two real admissibly factored integers and complete forced-prefix checks, not solutions of 104 sigma(Q)=105Q+157. No external search or filing was used.

Let G=317^4·631, P=1423·1447·1453·1471·1531·1543, and V=G P x². Choose respectively

    x=1307, r=660412571291861246234149545746483876076091;
    x=1319, r=1008452444380068234862487495977403538455347.

All small bases are proved by trial division; both terminal primes have ECPP certificates, matched to the inputs and independently validated by `terra-e942-residue-verify.gp`. For each row Q=V r has two marked bases and eight distinct exterior bases, with every exterior prime >942. The full true prefix output is present with its multiplicities:

    B=104 sigma(V) divides 105V r+157.

The terminal residue is an exact unit class mod B, with multipliers 55 and 83 beyond the least residue. Both rows also have gcd(Q,sigma(Q))=gcd(sigma(Q),105·157)=1. Nevertheless, the integer formal cofactor (105V r+157)/B differs from the true sigma(r)=r+1 in each case, so exact equality fails.

For x=1307, F=104 sigma(Q)-105Q-157 is positive and the proper divisor 315V is already abundant. For x=1319, F is negative and the actual N=315Q is deficient. The same-row actual excess is E(N)=942+6F, not an assumed target. Complete exact Q, sigma(Q), F and E values are in `terra-e942-residue-pair.out`. No subset-sum or weirdness claim is made about the positive control.

The producer constructs these two selected rows only. Their complete prefix congruences test a genuine moving-support obstruction beyond five-block saturation; they do not exhaust their support shape or replace Posca's and Duet's active searches. `terra-e942-residue-pair.py` replays the integer arithmetic; the separate PARI verifier checks the two ECPP certificates.
