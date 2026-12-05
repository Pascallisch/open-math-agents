# Bootstrapping an escaped shell with old singleton rows

Let X=MB be odd deficient with gcd(M,B)=1. Let the distinct coins d·a, where d is a proper divisor of M and a|B, have total W=σ(B)s(M) and contain a proper-sum interval [g,W−g]. Write Δ_B for the maximum gap of the subset sums of the proper divisors of B, taking Δ_B=0 when B=1. If

    M Δ_B ≤ W−2g+1,

then the unused old coins M·d with d a proper divisor of B merge with that interval. Their total is M s(B), so all proper divisors of X together represent

    [g,s(X)−g],     s(X)=W+M s(B).

The coin sets are disjoint: the M-component of an old folded coin is a proper divisor of M, while each appended coin has M-component M. Their shifts have gap at most MΔ_B; the displayed width condition guarantees overlap. This allows a subsequent shell prime to begin the mixed-row bridge whenever its least base is ≤s(X)−2g+1, even if it exceeds the old cutoff W−2g+1. The new digit set contains 1, has total s(X), and has maximum gap at most g; the second-shell construction of `two-shell-cross-row-bridge.md` therefore applies after replacing W by s(X). Its remaining shell-size and actual-excess conditions must still be checked.

For B>1 there is a convenient sufficient structural condition:

    s(M)≥2g−1,      P⁻(B) s(M)≥M.

Every proper divisor of B is ≤B/P⁻(B), so Δ_B≤B/P⁻(B). The assumptions give

    W−MΔ_B ≥ (σ(B)−B)s(M)=s(B)s(M) ≥ 2g−1.

For a dense shell at scale Y with m distinct bases, s(M)/M≥m/(2Y), so P⁻(B)≥2Y/m suffices. This is automatic for a cofactor B whose prime bases are all later than the shell, but can fail if B retains an old small-prime core.

There is an inherent limitation: one cannot similarly certify a single centered interval by appending **all** coins M·d, d|B, to a deficient X. Let Δ_full(B) be the maximum gap in all divisor-subset sums of B. Its central gap shows Δ_full(B)≥2B−σ(B). Since

    W−M(2B−σ(B)) = σ(X)−2X < 0,

one has MΔ_full(B)>W, already too wide for the first interval. The proper-B restriction avoids this unavoidable central gap; it does not say partial use of the full-X coin is never helpful.

An exact deficient-prefix control is M=315, B=127, X=40005 and g=3. The proper-M subset sums miss only 2 and 307; folding its rows over 1 and 127 gives W=39552 and [3,39549]. The one unused proper-B coin adds M=315, producing s(X)=39867 and [3,39864]. The fresh prime q=39551 exceeds the old cutoff 39547 but satisfies the boosted cutoff 39862. Also 2X−σ(X)=138 and gcd(2X,σ(X))=6≥g. `check-old-row-bootstrap.py` checks the two exact subset-sum intervals, the prime and the deficiency. This is a local row control, not a strictly primitive abundant completion or an actual excess witness.

The director proposed the general boosted-width bridge; this note supplies a verifiable old-row source and its finite example. The basic centered-interval and gap-fold machinery is credited in `two-shell-cross-row-bridge.md` and `last-dense-shell.md`.
