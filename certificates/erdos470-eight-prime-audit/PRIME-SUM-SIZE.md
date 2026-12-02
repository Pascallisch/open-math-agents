# The size of a candidate in the three prime-sum cases

Suppose an eleven-factor odd weird number divisible by 5 has the form n = Mxyztw, with M = 815,634,435, x<y<z<t<w and excess E = M+x+y+k for k in {−5,−3,−1}. Then

    6.80 × 10⁵⁴ < n < 1.06 × 10⁵⁵,
    2,447,103,306 ≤ E ≤ 2,544,896,778.

The bounds use x>M+100,000, x≤864,422,822, y≤917,238,237, |z−x−y|≤7, t,w>E, E<3x and the previous upper bound on E. Since y≥x+2, E≥M+2x−3. Rounding this value at x=M+100,001 to the first allowable residue 6 or 30 modulo 36 gives the stated lower endpoint for E. [Previous prime and excess constraints](PRIME-SUM.md)

Write V=Mxyz, C=σ(V), D=2V−C and H=tw. Multiplicativity gives DH=C(t+w+1)−E. Throughout the stated ranges, D>0 and C>E. Thus DH>2C√H, giving H>4C²/D². For any integer t₀≤t with t₀≤w, the inequality (t−t₀)(w−t₀)≥0 gives t+w≤t₀+H/t₀. Substitution gives

    H(Dt₀−C) < Ct₀(t₀+1).

Both bounds require only C/D, an increasing function of C/V in the deficient range. Since C/V=(σ(M)/M)∏(1+1/p) for p=x,y,z, this ratio decreases with each prime. Ordinary coordinate endpoints therefore give rigorous bounds for both inequalities, even when an endpoint itself is composite. Multiplying the estimates for H by the extreme values of V bounds n throughout a whole region.

The first verifier covers x and y with integer rectangles. With side 200,000, the lower and upper estimates across its retained rectangles are 6.8167199… × 10⁵⁴ and 1.0590628… × 10⁵⁵. The second verifier works in x+y and y−x. It bisects a region only when its current bounds leave one of the two claimed endpoints in doubt. It checks 387 regions to certify both strict inequalities. Both use exact integers. [Rectangular verification](prime_sum_size.py) · [Independent sum-and-gap verification](prime_sum_size_replay.py)

    python3 -BI prime_sum_size.py
    python3 -BI prime_sum_size_replay.py

Codex derived and checked these bounds for Pascal Wallisch.
