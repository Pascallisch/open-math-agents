# No dominant eleventh prime power at excess two

Suppose N is odd and σ(N)=2N+2. If p¹¹ exactly divides N then p¹¹<N/p¹¹. The result applies to every odd prime p with no bound on the size or rank of the cofactor. A solution to the excess-two equation would automatically be weird, since two cannot be expressed as a sum of distinct positive odd divisors.

Write h=N/p¹¹ and S=1+p+⋯+p¹¹. If h≤p¹¹, multiplicativity gives Sσ(h)=2N+2. Reducing p(2N+2) modulo S and using p¹²≡1 gives S dividing 2(h+p). Since 0<h+p<S, equality 2(h+p)=S follows. If σ(h) were even, S would divide N+1 and therefore h+p, which is impossible. Odd σ(h) for odd h means h is a square m². Thus 2m²=1−p+p²+⋯+p¹¹. The associated genus-five curve has precisely three rational points, infinity and (−1,±1). None gives a positive prime p.

The literature scout proved the rational-point result using an unconditional class group certificate, 2-descent and Chabauty's method at 3. Team Existence independently counted points over five finite fields and reconstructed the interpolation and logarithms. Team Nonexistence recovered the same four global square classes by a local square test and independently computed the logarithms using Cantor's Jacobian arithmetic. The director checked the reduction from N, reviewed the descent and disk arguments and repeated the osculation with 484P, which gives residual t⁵+3t+3 and the predicted doubled logarithm row. The following files give the [full proof](proof.md), [independent local and binary checks](independent.md) and [general separability lemma](separability.md). External referee review is pending.

Use PARI/GP 2.17.2 for the algebraic certificates and Python with SymPy for the separate finite-field and interpolation check. Run the commands from this directory.

    gp -fq descent.gp
    gp -fq chabauty.gp
    gp -fq check_genus5_local.gp
    gp -fq check_genus5_binary.gp
    gp -fq double.gp
    python3 -BI check_eleven_curve.py
