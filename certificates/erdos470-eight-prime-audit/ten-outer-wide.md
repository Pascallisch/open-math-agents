# The four largest primes at the remaining ten-factor prefix

Let m=3·5·7·11·547·1291=815634435, S=σ(m)=2m−6 and T=S−m=m−6. Consider n=mxyzw for distinct primes m−11<x<y<z<w. If z−x≥11 and n is primitive abundant, n is semiperfect. Thus this part of the ten-factor search leaves only z−x≤10. The result concerns the outer range x>815634424 at this particular prefix. The earlier certificates establish squarefreeness at ten factors and the necessary congruence E=σ(n)−2n≡6 or 30 mod 36. [Squarefreeness at ten factors](ten-squarefree.md) · [Excess congruence](small-excess.md)

Run the scalar checks and the exact core subset-sum calculation with assertions enabled.

    python3 -B -I check_ten_outer_wide.py

## The starting interval

Write P for the list of all 63 proper divisors of m in increasing order. Its total is T. Subset sums of P contain [3,T−3]. The verifier starts with a bitset, then checks that every later entry d≤H−5 for the preceding sum H, so the interval and its translate by d overlap or touch. The largest ordering gap, defined as d−H, is 2.

The primes m−4 and m+26 are consecutive within the outer range. Therefore x≥m−4 and y,z≥m+26. Abundance requires S(x+1)(y+1)(z+1)(w+1)>2mxyzw. Each factor (p+1)/p decreases with p. Evaluating it at four boundary tuples, the verifier obtains x≤⌊4m/3⌋, y≤⌊3m/2⌋, z≤2m−55 and w<m².

Take L=m+3 and δ=2L−1. Every possible positive E<L is covered by P. Indeed m≡3 mod 36, so the largest eligible E below L is m−9=T−3 and the smallest is at least 6.

Set a=min(m,x), b=max(m,x). The subset sums of the three separate divisors m,x,z in increasing order are

    0, a, b, z, a+b, a+z, b+z, a+b+z.

Here b<z<a+b follows from the prime order and z≤2m−55. Among the six interior shifts the possible consecutive gaps are b−a, z−b and a+b−z. The first two are at most m−11 by the preceding bounds. The last equals m+x−z≤m−11 by the assumed spread of x,y,z. Thus the translates of [3,T−3] by the six interior shifts overlap or touch, each having T−5 integer positions. Their union contains the central interval of P,m,x,z with margin a+3 and hence also with margin L. Adjoin y. Its size is at most the current total minus δ since y≤z≤x+z−11. The interval persists with the same margin. The ordering P,m,x,z,y has maximum gap at most 6, attained at m.

## Extending through the remaining divisors

Adjoin x times every entry of P except 1 in the original order. For an entry xd with original predecessor sum H, the available previous total is T+m+x+y+z+x(H−1). Hence the condition xd≤previous total−δ is equivalent to x(d−H)≤y+z−11. This follows from d−H≤2 and y+z−2x≥11. Adjoin the analogous y and z layers, each omitting its already used singleton. The completed x layer contributes Tx to the predecessor total and Tx≥2z+11; the same interval extension holds. All entries added this way have negative ordering gaps.

Next adjoin xyP, xzP, yzP and xyzP in that order. For an entire layer kP the sufficient condition is 2k≤V−δ, where V is the total before adjoining the layer. This follows from k(d−H)≤2k. Before the first pair layer, V=m+T(1+x+y+z). The verifier checks 2xy+11≤T(x+2y)≤T(x+y+z). For the first inequality, 2xy−T(x+2y) increases in each variable over the permitted range since x≥m−4>T and 2y>T. Its upper corner suffices. The xy layer contributes Txy≥2yz, enough for both later pair layers.

For xyz, abundance gives 1/x+1/y+1/z+1/w>3/m. Otherwise expanding the geometric series in the sum of these reciprocals would give ∏(1+1/p)≤1/(1−3/m), contradicting abundance. As the first three are the largest reciprocals, their sum exceeds 9/(4m). Since 9T≥8m, it follows that T(xy+xz+yz)>2xyz and the last layer fits.

The resulting list consists of m and all divisors from P multiplied by each divisor of xyz. Its total is now V=m+T(1+x)(1+y)(1+z). Its interval has margin L and its gap is at most 6. Adjoin the w-scaled copy of the entire list, which satisfies 6w≤V−δ by w<m² and the recorded lower bound on V. All listed divisors of n are distinct and proper. The completed interval reaches (1+w)V−L. Deficiency of mxyz gives E<σ(mxyz)=S(1+x)(1+y)(1+z). The completed upper endpoint exceeds this bound since (1+w)T≥S+1 and (1+x)(1+y)(1+z)≥L. Every positive admissible E is represented, so its complementary subset of proper divisors represents n.

Codex prepared this calculation for Pascal Wallisch, building on the team's prime-prefix and proper-divisor interval certificates. [Earlier work and contributor credits](ten-squarefree.md)
