# An obligatory cyclotomic output in singleton E42

Assume 13 sigma(qH²)−15qH²=7, q>42 prime fresh to H, and all prime bases of H>42. The equality gives sigma(qH²)=1 (mod 3), gcd(qH²,sigma(qH²))=1, and sigma(qH²) coprime to 3,5,7. Since sigma(q)=q+1 is not divisible by 3, q=1 (mod 3) and sigma(H²)=2 (mod 3).

For p^e||H with p=2 (mod 3), sigma(p^(2e))=1 (mod 3). For p=1 (mod 3), this factor is 2e+1 (mod 3). Therefore at least one p=1 (mod 3) has e=2 (mod 3), and no p=1 (mod 3) has e=1 (mod 3). In fact the number of e=2 (mod 3) blocks is odd.

For any such mandatory p, n=2e+1 is odd and n=2 (mod 3). Some prime v|n satisfies v=2 (mod 3), hence v>=5. The full cyclotomic factor Φ_v(p) divides sigma(p^(2e)) and Φ_v(p)=v=2 (mod 3). It is odd, so there is an odd prime ℓ=2 (mod 3) that divides Φ_v(p) to odd valuation. The 5-coprimality condition prevents ℓ=5.

For such ℓ, either ℓ=v and p=1 (mod v), or ord_ℓ(p)=v. In the second case ℓ=1 (mod 2v) and ℓ=2 (mod 3), hence ℓ=2v+1 (mod 6v). The exact equation also forces

    (−105q / ℓ)=1,                                       (1)

because ℓ divides sigma(qH²) but not qH², and 13 sigma(qH²)−15qH²=7. No ℓ=13 exception arises since ℓ=2 (mod 3). This gives an obligatory factorwise output condition at arbitrary rank; it does not by itself rule out the branch.

In particular, when v=5 the ℓ=v case is excluded and an output prime ℓ=11 (mod 30) is mandatory. For the existing actual near-threshold cofactor containing H's block 43², Φ5(43)=3500201 is prime and is 11 (mod 30). Moreover (−105/3500201)=1, so every exact singleton completion of *any* rough cofactor containing 43² must have q quadratic residue modulo 3500201. This applies equally to arbitrarily many additional blocks, while their own equations may impose more restrictions. A second control Φ5(67)=761·26881 has mandatory ℓ=761, demonstrating that the cyclotomic output need not itself be prime. The replay e42-forced-cyclotomic.py checks both controls using exact SymPy primality, factorization and characters. Neither control is a witness.
