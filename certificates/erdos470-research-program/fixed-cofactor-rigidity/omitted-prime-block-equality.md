# Omitting input blocks from exact excess congruences

Let N be odd strictly primitive abundant, E=σ(N)−2N, and let q^b be any complete prime-power block, with H=N/q^b. Suppose an integer e satisfies

    0<e<2H,  e≡σ(N) (mod 2),  H | (σ(N)−e).

Then E=e. Indeed H is odd, so the last two conditions imply 2H|(E−e). Strict primitivity gives E(N/q)<0 and the deletion identity gives

    0<E=qE(N/q)+σ(H)<σ(H)<2H.

Since e also lies strictly between 0 and 2H, the multiple E−e of 2H must vanish. The inequality σ(H)<2H follows from strict primitivity because H is proper.

In particular, for squarefree odd strictly primitive abundant N, the exact excess-two congruence σ(N)≡2 mod p at every input prime except one automatically forces E=2 and the missing congruence. The omitted CRT modulus H is odd and >1, and σ(N) is even because N is a nonsquare. For arbitrary exponents the same conclusion holds if the congruences are imposed modulo the full remaining prime-power blocks and σ(N) is even. No rank bound enters.

There is also a bounded multiplier with multiple blocks omitted. If N=C∏_{i=1}^t Q_i, each Q_i a complete prime-power block, C|(σ(N)−e), e≡σ(N) mod2, and 0<e<2C, then

    E=e+2Cz,   0≤z<min_i ∏_{j≠i} Q_j.

The nonnegative integer z arises because −2C<E−e, while the upper bound follows from E<σ(N/Q_i)<2N/Q_i for every i. A sharper exact cutoff is z≤min_i floor((σ(N/Q_i)−1−e)/(2C)). One omitted block gives z=0; two give z<min(Q₁,Q₂), not necessarily zero.

The hypotheses are essential. With N=945, H=135=N/7 and e=165, N is strictly primitive, σ(N)=1920 and E=30; 0<e<2H and H|(σ(N)−e), but the parity differs and E≠e. Without primitivity, take N=10395=945·11, H=945 and e=360: σ(N)=23040, E=2250=e+2H, and all displayed congruence, parity and target-size conditions hold. This N is nonprimitive because H is abundant.

The director proposed the omitted-block lemma. `general-proof-frontier.md` previously recorded the all-block empty-core criterion but not this omission or the bounded missing-block multiplier. Broader historical priority has not been checked.
