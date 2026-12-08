# Remainder residue and correlated early output blocks

8 December 2026, Nonexistence II. These observations extend the director's fixed-slope and explicit positive-remainder deductions as independently checked in `fixed-slope-numerator-independent-audit.md` and `explicit-positive-remainder-bound.md`. The explicit constant below is conditional on that latter elementary proof, whose separate independent audit is pending. No novelty claim is made for the elementary periodicity argument.

Keep the rigid deficiency-six hypotheses, P=3L=1155T, gcd(P,R)=1, E=2P+Δ, and write P=Bn, Δ=An with gcd(A,B)=1. Since L is odd and Δ is a multiple of 6, the corrected physical identity gives

    σ(R) ≡ −Δ/6 (mod L),
    gcd(σ(R),L)=gcd(Δ/6,L),
    L/gcd(σ(R),L)=B.                                       (1)

For the last equality let v=Δ/6. Then gcd(P,Δ)=gcd(3L,6v)=3gcd(L,2v)=3gcd(L,v), because L is odd. Thus the denominator B from the reduced geometric slope is exactly the divisor-sum output quotient, not just comparable to it. All statements use the same actual R and E.

Let k0=3+m−Σc_i denote the early-index coefficient in the preceding source, and F the rational terminal approximation there. In the physical range Δ≥10^8 and Δ≤P/5 define

    J=9A²(t−F+1_{e=1}) ∈ Z_{>0}.

The exact arithmetic of 9A²F gives the congruence

    J ≡ B²(9−k0) (mod A).                                 (2)

Let a0 be the least strictly positive representative of this class, taking a0=A if the residue is zero. Since J>0, (2) implies J≥a0. Combining with the explicit upper bound J<450B²/Δ yields

    B > sqrt(a0 Δ/450).                                    (3)

This refines the earlier B>sqrt(Δ/450) whenever the actual residue a0 exceeds 1. In particular A|(k0−9) forces a0=A and B>sqrt(AΔ/450); the converse implication is not claimed. The four actual menus give 7≤|k0−9|≤20, but a0 otherwise varies with B modulo A. No uniform lower bound on a0 beyond 1 follows from this residue alone.

## Why common close bases alone do not bound (1) from above

Let M>1 and let v_1,...,v_h be any integers coprime to M, including any admissible three close early prime bases. Put n=M φ(M). For each base independently choose its height to be either n−1 or n. Euler periodicity makes the first n terms of 1+v+v²+... a union of M blocks of φ(M) terms, so

    σ(v^{n−1}) ≡ 0 (mod M),    σ(v^n) ≡ 1 (mod M).

Thus the prescribed input bases can produce any selected pattern of 0 or 1 residues across their output blocks, even if they are separated by only 2,4,6,8 or 10. All chosen heights are positive and may be arbitrarily increased by multiples of n without changing these residues. Taking M=L and all exterior heights equal to n gives σ(R)≡1 mod L, hence L/gcd(L,σ(R))=L. Therefore the close input offsets and arbitrary heights, by themselves, do not give a nontrivial upper bound on that quotient.

This is an algebraic modular control, not a physical counterexample to the original problem: the constructed heights are not asserted to satisfy the exact actual-excess equation, the terminal-size window, or strict primitivity. Any useful upper bound must exploit those simultaneous conditions or another constraint on the heights/output factors, rather than common small base gaps alone.
