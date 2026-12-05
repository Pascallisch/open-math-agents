# Higher-power screen after the 2-adic and mod-13 constraints

Suppose 13 sigma(qH²)−15qH²=7, q odd prime fresh to H, and H is square. For every prime p and j>=0, sigma(p^(4j))=1 (mod 4), so S=sigma(H²)=1 (mod 4). Also H²=1 (mod 16). Reducing 13(q+1)S=15qH²+7 modulo 8 gives q=3 (mod 4). Reduction modulo 16 then gives q=3 (mod 8). In the rough case the mod-3 equation also gives q=1 (mod 3), hence q=19 (mod 24). Finally, qH²=3 (mod 13) and H² is a fourth power, giving q=1,3 or 9 (mod 13).

The earlier moving-family screen takes H=43²Z² with gcd(Z,43)=1, ℓ=Φ5(43)=3500201, and c=−7/(15q·43⁴) (mod ℓ). Exact equality implies c is a fourth power modulo ℓ. The earlier controls q=103 and q=757 fail q=3 (mod 8), so their quartic behavior was not a genuinely stronger filter.

Replacement exact controls survive q=19 (mod 24), the mod-13 restriction, and the factorwise (105/r)=1 screen for odd r|q+1:

* q=523, q+1=4·131, c=1296569: c^((ℓ−1)/4)=1 (mod ℓ).
* q=5443, q+1=4·1361, c=1496240: c^((ℓ−1)/4)=−1 (mod ℓ).

Thus for q=5443 no cofactor of the form 43²Z², gcd(Z,43)=1, can satisfy the exact equation, although q passes the preceding simple tests. This is a rank-independent exclusion for that q and shape, not a proof excluding moving q.

The concrete deficient control q=5443, H=43²·47² also passes gcd(qH²,sigma(qH²))=1, sigma(qH²) coprime to 105, qH²=3 (mod 13), the equation modulo 16, and all odd-output quadratic characters. Its sigma factorization is 2²·11·31·1361·14621·3500201; its exact residual is −127001740943385360. Thus it is no witness. Replay e42-quartic-moving-strong.py using SymPy.
