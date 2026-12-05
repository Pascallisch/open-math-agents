# Low-band converse and the central-gap exception

Let M≥3 be odd and deficient, s=σ(M)−M, g=M−s>0, and A the subset sums of proper divisors of M. Let H be its missing nonnegative values strictly below the midpoint of [0,s], suppose H is nonempty, and F=1+max H, L=s−2F+1. Thus [F,s−F] is in A by reflection. Let p be a fresh odd prime with p≤L and Y=A∪(M+A). Take F≤n<3p with n,n−p∉Y. Put S=M+s and w=min(n,S+p−n). Then F≤w<3p, both w,w−p are absent from Y, and exactly one of the following holds:

1. w=p+s−h for h∈H, 2p>s−h, and either 0<p−h<g or p−h−g∈H.
2. w−p=s+d for 1≤d<g, with 2d+p≤g and s+p<w<M (overlapping translates of the central gap).

In particular the requested Duet-target converse holds if g≤floor((s+1)/2)+2. No assumption F≤(s+1)/3 is needed.

Proof: S−2p≥4F+g−2≥F, so reflection does not leave the lower band; also w−p≤(S−p)/2<M. If w−p<0, w lies in the represented center. If w−p∈H, then w≤p+F−1≤s−F and w is again in the center. It cannot be a represented value. Thus its only possible gaps below M are s−h with h∈H or s+d with 1≤d<g.

If w−p=s−h, the inequality w<3p gives 2p>s−h. If w≤s, it is s−h′ for h′∈H and p=h−h′. With hmax=max H, p≤s−2hmax−1 and p≤hmax−h′ together imply 3p≤s−2h′−1<w, contrary to w<3p. Hence w>s. If w<M then 0<p−h<g. If w≥M, w−M=p−h−g lies in [0,s−F], using midpoint orientation and p≤L; it must be in H. This is case 1.

If w−p=s+d, midpoint orientation gives 2d+p≤g. Hence w=s+p+d<M, giving case 2. Also w<3p yields p>s/2. If s is even, this and 2d≥2 give g≥s/2+3. If s is odd, g is even and p odd, so g≥floor((s+1)/2)+3. Thus case 2 is impossible under the stated relaxed g bound.

The exact taxonomy, the removal of the extra F inequality, and the relaxed bound were proposed by the director; this independently checks the endpoint arithmetic. [Small replay](check-lowband-converse.py) directly tests the original stronger hypotheses for every odd M≤999 with a nonempty H and every allowed p,n; it found no counterexample. The proof, not this finite check, supplies the unrestricted conclusion. An exact-excess target and its gcd compatibility remain separate requirements.
