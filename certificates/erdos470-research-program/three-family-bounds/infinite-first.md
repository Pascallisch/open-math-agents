# Two unbounded families of first coefficients

Choose k≥1 and let B=3^k. Use either a=B−2 with M=B−1 or a=B+2 with M=B+1, requiring a>1. Write C for the integers with k ternary digits all 0 or 1, allowing leading zeros.

Every nonnegative integer n with n modulo M in C modulo M is a sum of distinct 3^i and a·3^i. To prove this, write its good residue as r=3u+e with e∈{0,1}. The successor good residue will be u+f·3^(k−1) with f∈{0,1}. At the minus sign B≡1 modulo M. It is enough to choose a column digit d congruent to e−f modulo M and to n modulo 3. If e=0 the eligible digits are 0,M,a. If e=1 they are 0,M,1. Each triple covers all residues mod 3. At the plus sign B≡−1 modulo M. We need d≡e+f modulo M. For e=0 use 0,1,a, and for e=1 use 1,a,a+1. Again each triple covers all residues. For n≥a+1 all digits are affordable, so (n−d)/3 is a smaller integer in the claimed set. Below this range each least representative in C uses only unit-ray ternary digits; the additional base cases at the plus sign, M and M+1, use 1+B and a respectively. This completes induction.

Let b>1 be odd, coprime to 3 and distinct from a, and put g=gcd(b,M). Every target n meeting

    n ≥ b(B²−1)/2   and   n modulo g belongs to C modulo g

is attainable from just 1,a,b at levels strictly below t when 3^(t−1)<n≤3^t. In particular the residue test is automatic when g=1. There is no upper bound on k, a, b, the target or the number of other prime factors in the divisor application.

Use corrections from b(C+B C) at the first 2k levels. At the minus sign C+C covers all integers from 0 through B−1 digitwise. At the plus sign C−C fills the balanced ternary interval [−(B−1)/2,(B−1)/2], missing only M/2 modulo M. For g>1 each residue in the image of multiplication by b has g preimages, so the single missing residue removes no possible correction modulo M. For g=1 at least one of the two distinct desired good residues 0,1 remains possible. This gives a correction leaving a good pair residue. A zero correction can always be replaced by b(B²−1)/2, using all 2k digits; that value is zero modulo M. All corrections are thus positive and affordable, so the residual is strictly below 3^t even at the upper endpoint. Since b≥5, t>2k. The distinct rays supply actual disjoint coins. As above, applying this to the positive excess through 3^(v+1) gives semiperfectness whenever 3^v exactly divides N and both coefficients divide its 3-free cofactor.

The director and Team Nonexistence independently obtained the residue induction. The director's 2k-column correction supplies the displayed polynomial-in-a, linear-in-b threshold and a constructive algorithm. Team Nonexistence independently checked the correction, multiplicities and upper endpoint. The program prints the actual summands at any covered input. [Constructor](divisor_certificate.py) · [Finite and endpoint tests](finite_controls.py) · [Output](finite-controls.txt)

    python -BI divisor_certificate.py 3 - 7 3000

Here a=25, b=7 and B=27. The routine returns distinct integers whose sum is 3000.
