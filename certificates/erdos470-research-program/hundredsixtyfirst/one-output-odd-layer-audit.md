# One outside output: odd valuation budget for large prime labels

Let U be an odd square, and suppose at most one distinct prime ℓ outside a fixed finite set E divides sigma(U). Put M=max(E union {2}) and let L be at least 2 and at least the odd part of every ℓ0−1 for ℓ0 in E. Consider any prime λ>max(M,L²,5) dividing a successor e_p+1 of an actual block p^e_p||U.

No fixed output ℓ0 in E divides Φ_λ(p): a primitive one would require λ|ℓ0−1, and the only possible nonprimitive exception is λ itself, which exceeds M. The stripped primitive part is nontrivial. Its prime factor ℓ′ is outside E and satisfies ℓ′=1 mod λ, so ℓ′ is the unique outside output ℓ and ℓ>λ. If the index exception λ also divided the factor, λ would be a second distinct outside output; hence that exception is absent. Thus the **full** repunit has the form

    Φ_λ(p)=ℓ^v,    v>=1.                                  (1)

The odd-length repunit square theorem of Ljunggren says the only relevant odd-base square exception is Φ5(3)=11². Since λ>5, (1) cannot have even v; every v is odd.

For one fixed λ, the map p -> Φ_λ(p) is strictly increasing, so distinct input bases give distinct odd v. If m_λ bases have λ dividing their successor, their valuations consume at least 1+3+...+(2m_λ−1)=m_λ² copies of ℓ. Distinct cyclotomic labels are distinct factors of the actual sigma, including when outputs coincide, so

    Σ_λ m_λ² <= v_ℓ(sigma(U)),                            (2)

with the sum over the specified large prime labels. In fact the same input p cannot contribute to two distinct such labels: p would have two different multiplicative orders modulo the unique outside prime ℓ.

The proof must apply Ljunggren to the **full** Φ_λ(p), before any exceptional factor is discarded. The exact control p=313, λ=3 has

    Φ3(313)=313²+313+1=98283=3·181².

Both 313 and 181 are prime. With E={3}, the sole outside part is a square; nevertheless the full repunit is not a square. Here λ belongs to E and is outside the large-label hypothesis. It demonstrates why a conclusion about the stripped factor alone would be invalid.

The bound L² is retained from the supplied hypothesis; the proof above actually needs only λ>max(M,5) at the fixed-output step. This is a conditional support/valuation bound, not a construction or an absolute bound on sigma(U). Small primality and factorization in the control are checked by `python3 one-output-odd-layer-audit.py`.
