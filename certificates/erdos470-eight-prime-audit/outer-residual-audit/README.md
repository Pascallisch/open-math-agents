# Independent audit of the 815,634,435 central interval

Write M=815,634,435, S=2M−6 and T=M−6. In the eleven-prime family under review, x<y are the first two primes after the core. The bounds are M−4≤x≤1,359,390,724 and M+26≤y≤S−23. The main central interval construction in the witness note is valid. The following independent checks strengthen its margin and separate the symbolic proof from the finite arithmetic.

## Core and extension

The first four proper divisors 1,3,5,7 represent every value in [0,16] except 2 and 14. At each remaining proper divisor d the previous total t satisfies d≤t−5. Thus the interval [3,t−3] joins its translate by d. The two holes 2 and its reflection stay impossible, while 0,1 and their reflections are always possible. Appending M to this exact description leaves precisely the listed nine holes in [0,S]. This proof uses only 16 initial subsets. `audit.py` also checks the prime extrema, seed and layer inequalities, divisibility-free bounds on the latter three primes, and the four support minima needed for monotonicity of the deficiency. At a cofactor u, extending any coordinate by one increases its absolute deficiency by the deficiency with the corresponding prime omitted. Coordinate induction proves the minima. Each corner test is separately affine. The inequality 2x≤S+y on the triangular prime domain follows from x≤S and x<y.

Let c be a represented integer coefficient for the y layer, let r be the least residue of E−cy modulo x, and suppose r is represented by the full core. If 0≤c≤c₀, E≥c₀y+3x and E≤(T−2)x−1, then b=(E−cy−r)/x is an integer in [3,T−3]. The lower inequality uses r≤x−1, while the upper uses r≥0 and c≥0. The three divisor classes used to represent r+xb+cy are disjoint by unique factorization. The upper endpoint and its reflection overlap, giving a central interval. Thereafter appending each unused divisor d≤V−2L+1 for current total V preserves margin L. The established interleaving argument extends the resulting full profile through the third and fourth primes. For the last prime w, either its excess is already covered at prefix u, or E≥2L−1 forces w≤(σ(u)−(2L−1))/6=(u+C)/6; this meets both interleaving bounds since C≥6u/7. The final represented excess is a proper-divisor sum, so its complement represents n.

## Four shifts cover every residue of interest

The largest core hole S−2 exceeds every allowed x. The remaining eight holes consist of 2 and M plus one of −8,−5,−4,−3,−2,−1,2. The coefficients 0,1,3,4 are represented by the two divisors y and 3y. Suppose the first three fail and let hⱼ=(E−jy) mod x for j=0,1,3. These are distinct holes since the primes x,y are coprime and x>3. Then x divides K=h₃−3h₁+2h₀. For K≠0 the verifier enumerates x=|K|/d at all positive integers d≤|K|/(M−4), tests primality by trial division, and recovers y=x+((h₀−h₁) mod x), since x<y<2x. None is admissible. If K=0 all three values lie in the cluster near M. A negative h₀−h₁ makes y=2x+h₀−h₁>S−23. Positive differences must be even. Of 336 ordered triples the sole surviving pattern is h₀=M−2, h₁=M−4, h₃=M−8 and y=x+2. Here h₄=M−10 is represented. This gives a full central interval with margin 4y+3x, for which every propagation inequality is independently checked.

For an even E in [3y+3x,4y+3x), the first three shifts suffice unless the twin exception occurs. In this case E is M−2 modulo x, with 0≤M−2<x and y=x+2. The specified interval is [6x+6,7x+8). Its sole possible residue representative is 6x+M−2, an odd integer. Thus every eligible E≥3y+3x is covered, giving a uniform preliminary bound E<3(x+y)≤8,971,978,695. This last parity step only uses direct representations below the full central interval, leaving the propagation proof intact.

Run `python3 -IB audit.py` for these claims. The independent integer-set replay in `integer_cover.py` uses libisl's exact Presburger arithmetic to intersect with the complements of genuine translated subset-sum families. It works in two integer variables x,y after substituting each of the 234 coarse affine offsets from the witness note. It enforces x,y odd and coprime to 3 and E≡6 or 30 modulo 36. Its tests relax primality, so integer-set emptiness also excludes prime coordinates. The x and y divisors used for a translate ux+vy come from distinct layers. Each coefficient 0,1,3,…,11 belongs to the proper core sums.

Both integer-set searches complete with zero surviving offsets. The first eliminates E≥3x. The second restricts every possible exception to E=M+x+j for (y−x,j) in {(4,−4),(2,−2),(6,−2),(6,2),(10,2),(4,2)}, or E=M+x+y+k for k in {−5,−3,−1}. The precise claim is a necessary condition on an odd weird candidate in the specified eleven-factor family. The linear searches involve no candidate factorization or proof for other prime-factor shapes.

```sh
python3 -IB audit.py
python3 -IB integer_cover.py three
python3 -IB integer_cover.py classify 4,-4 2,-2 6,-2 6,2 10,2 4,2
```

The integer-set bounds assume the earlier fixed-core lower bound E≥1,631,269,518. To see that the coarse offsets exhaust the candidates, start with the 26 shifts 0,x,y,x+y,3x,4x,…,24x. Each is attained by xP and the singleton y. The gaps between these shifts are at most x<S because x<y<2x. The last shift is at least 10y+3x. Therefore every E under consideration lies in one translated [0,S]; avoidance of the actual subset sums forces the corresponding core residual to be one of the nine holes. The 234 CLIs inputs are exactly these 26 translates times nine holes. The congruence condition holds since S is divisible by 36 and n/3 is coprime to 6.

The witness lane derived the exception and the nine affine possibilities. The formal-verification lane supplied the independent integer arithmetic and exact libisl replays in this directory.
