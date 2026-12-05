# Freezing a forced output supplier: an exact obstruction to the shortcut

Team Nonexistence supplied this construction. The director independently verified the arithmetic and identified the specific inert output 43. A necessary nonexceptional supplier need not leave another forced output after it is frozen into the deficient prefix. The following is a realizable prefix and local-congruence control; it is not an exact high-gap completion.

Take X=40005, A=13335=3·5·7·127, B=13312, exceptional squareclass v=23, and E=2X·23=1840230. Choose a prime

    r≡1 mod A,  r≡−1 mod23,  r>E,

and set W=r^(A−1), X′=XW. Such r are arbitrarily large by CRT and Dirichlet; for example r=4667251. The square W is a single nonexceptional supplier whose successor A is divisible by each of 3,5,7,127. LTE gives ν_ℓ(σ(W))=ν_ℓ(A)=1 at each ℓ|A. Consequently gcd(2X′,σ(X′))=2X: all prime-power factors of 2X have entered σ(XW), and the new r does not divide σ(X)σ(W). Also X′ is deficient because I(W)<r/(r−1) and r>2X/(2X−σ(X)).

The renormalized coefficients and target are therefore

    A′=2X′/gcd(2X′,σ(X′))=W,  m′=E/gcd(2X′,σ(X′))=23,
    sf(A′)=1,  sf(2E·sf(X′))=23.

Thus the inherited forced divisor sf(A′)/gcd(sf(A′),23) is 1. Moreover A′≡B′≡1 mod23: W≡1, σ(W)≡1 and A≡B mod23. A hypothetical pure-23 residual tail, for which V≡1 and σ(V)≡0 or 1 mod23, passes this mod-23 test by taking its latter case. Hence freezing suppliers and repeating only the old forced-output and mod-v tests cannot automatically close the branch.

The full output-character condition is essential. For the displayed concrete r, 43 divides σ(W), since ord₄₃(r)=21|A; but (−23/43)=−1. This prefix is consequently excluded as part of a true fixed-character candidate. In particular the construction does not assert that arbitrarily large suppliers satisfying the entire infinite character sieve exist.

Nevertheless no *fixed finite list* F of extra forbidden odd output primes outside A·23 can by itself block this prefix mechanism. CRT and Dirichlet allow arbitrarily large primes r≡1 mod A∏_{ℓ∈F}ℓ and r≡−1 mod23. For each ℓ∈F, σ(W)≡A≠0 modℓ, while all four required old output primes are supplied with exact valuation one. The supplier's reciprocal weight 1/r tends to zero. An infinite sieve or a different global argument is therefore essential to the freezing approach; existence of full-character-compatible suppliers remains open. `check-frozen-supplier-control.py` verifies the concrete prime and congruences with modular arithmetic, without constructing W.

The separate valuation lemma in `exceptional-output-budgets.md` also checks: for odd ℓ|A, ℓ∤U and νℓ(A)≠νℓ(m), νℓσ(U) is their minimum. When those valuations coincide, the same equality holds if (−sf(Am)/ℓ)=−1, because cancellation would force the square U to be a nonresidue. For ℓ−1 a power of two and U square, contributing bases are 1 modℓ, and LTE gives νℓσ(U)=Σνℓ(a_p+1). The stated 40005 one-supplier cases at 3 and 5 follow. These exact supplier counts still do not bound the reciprocal mass of exceptional blocks.
