# Fixed-kernel height with a bounded-rank moving anchor

Let 2σ(H)=3H+w with w∈{1,7}, H odd and 3∤H, and let K be the fixed squarefree kernel of H. Let H=LB be unitary, with ω(L)≤t, all odd-exponent prime blocks contained in L, B>1 and I(L)<3/2. Set Q=P⁻(B) and γ=(3/2)/I(L)>1. Then, conditional on the previously established fixed-character averaged Bombieri–Vinogradov/upper-sieve estimate,

    log B ≫_{K,t} Q^γ sqrt(log Q loglog Q)       (Q sufficiently large).

The constants do not depend on the particular L or the rank of B. Such an anchor can only exist if it contains the full support of K; the deficient-index condition is a hypothesis, not automatic for every divisor.

For an odd output prime ℓ∤6wK of σ(H), one has ℓ∤H and 3H≡−w, hence (−3wK/ℓ)=1. The odd E=2 case w=1 cannot have K=1: a square H gives 2σ(H)≡2 mod4 but 3H+1≡0. In the E=14 case w=7, K=7 would make H≡7 mod8, while every nonsquare H in this equation is 3 mod8. For the remaining fixed K, the quadratic conductor of −3wK is either even or has at least two odd prime factors, so its field is not the quadratic subfield of any odd-prime cyclotomic field. All exceptional output primes divide the fixed integer 6wK and are removed once and for all. The fixed-field averaged sieve therefore supplies the same all-scale menu estimate as in fixed-excess-growing-mass-audit.md; the square B has only odd successor labels.

The bounded-rank uniformity uses the independently checked even-denominator STOP bound. Put B_t=1+5t(3/2)^t. For L>1 with at most t bases, the positive integer 3L−2σ(L) and gcd(L,3)=1 imply

    3/2−I(L) ≥ 1/[2 B_t^(2^(2t))],
    γ ≥ 1 + 1/[3 B_t^(2^(2t))].

For L=1, γ=3/2 directly. Also γ≤3/2. Thus the usual Mertens subtraction at X0=e^(−4)Q^γ is uniform over all anchors: for Q large in t it leaves ≫1/log Q reciprocal mass above X0. On shell j, sieve out input exponents below c sqrt(log Q loglog Q)·2^(−j/2); the combined removed mass is O_K(c/log Q). A sufficiently small c leaves ≫1/log Q mass at high exponents, each contributing a·p log p≫Q^γ sqrt(log Q loglog Q) log Q. Summing a log p yields the height bound.

For any fixed η>0 set fη(p)=sqrt(log p)/(loglog p)^(1/2+η). The same all-scale fixed-K sieve bounds by O_{K,η}((loglog Q)^−η) the reciprocal mass of B bases whose actual successor has a prime factor ≤fη(p). Since log I(B)>log γ, the outside-menu bases satisfy

    Σ_{outside} 1/p ≥ (1−1/Q)[log γ−O_{K,η}((loglog Q)^−η)].

This is uniform for the moving bounded-rank anchors and arbitrary exterior rank; it is an asymptotic necessary condition, not a proof of nonexistence. The fixed-seed exponent 2/I(seed), and the triangular-shell mechanism, already appear in inert-successor-uniformity.md:188. The present 3/2 target, fixed moving kernel and bounded-rank-uniform anchor are the scope of this transfer, not a claim of the first such height argument.
