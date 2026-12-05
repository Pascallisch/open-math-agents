# Three-halves deletion inequality for odd deficient-perfect numbers

The director's strengthening of Claude Duet's deletion argument is correct. If y>1 is odd, g=2y−σ(y)>0 and g|y, then y is a square and, for every q^b||y with H=y/q^b,

    3q ≤ 2H−1.

In particular 3(P⁺(y))³<2y. The result has no rank, height or subset-sum-density assumption.

For H=1, g is coprime to q, so g|q^b implies g=1, impossible for an odd prime power q^b with b even and positive. Otherwise H>1 is an odd square, b≥2 is even, S=σ(H) and d=2H−S are odd, with d>0. Assume 3q>2H. Since g=dq^b−Sσ(q^(b−1)), two cases arise.

If q|g then q|S. As S odd and 0<S<3q, S=q. Since H>1, q=S>H. Also q∥g and g/q=dq^(b−1)−σ(q^(b−1)) must divide H. For d=1 it is negative; for d≥3 it is greater than q^(b−1)≥q>H. Both are impossible.

If q∤g then g|H. Put L=dq−S. Positivity of g forces L>0; it is even. If d=1, S=2H−1 and L=q−S≥2 imply q>S>H, while the geometric sum gives g>q^(b−1)>H, impossible.

For d≥3, write

    L = g/q^(b−1) + S(1−q^(−b+1))/(q−1).

The first term is at most H/q<3/2. Since 2H≤3q−1 and d≥3, S≤3q−4<3(q−1), so the second term is less than 3. Hence L<9/2. On the other hand L=3q−2H+d≥4, so evenness forces L=4, d=3 and 3q−2H=1. Thus S=3q−4 and

    g=q^(b−1)+q^(b−2)+⋯+q+4.

If b≥4 this exceeds H=(3q−1)/2, impossible. For b=2, g=q+4 and H<2g; since g|H, H=g, which forces q=9, not prime. This contradiction completes the proof. The step S<3(q−1) uses d≥3 and 2H≤3q−1; S<3q by itself would not suffice.
