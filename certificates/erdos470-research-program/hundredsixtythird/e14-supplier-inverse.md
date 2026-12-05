# Exact terminal inversion for the excess-14 supplier

Suppose N=3H, 3∤H, 5·7|H, 11∤N and 13∤N, and 2 sigma(H)=3H+7. Then sigma(N)−2N=14. The only proper divisors <=14 are 1,3,5,7; their distinct subset sums omit 14. Thus any actual solution with these hypotheses is an odd weird number, independently of a chain hypothesis.

In the raised-core branch additionally assume 5^b,89^d occur with b,d even, 97^e occurs, and c=v7(N)>=2. Since sigma(N)=2N+14 has 7-adic valuation exactly one, odd e is impossible: 97=−1 mod 49, so the 97 block would supply at least two factors of 7. With e even, the 97 block supplies none. The even 5 and 89 blocks supply none, as 5 and 89 have order 6 mod 7; the 3 and 7 blocks supply none either. Exactly one fresh prime-power block s^a therefore supplies 7, to valuation exactly one. This conclusion is not asserted for c=1.

For s≠7, its possible local shapes can be stated without searching exponents:

* If s=1 mod 7, require v7(a+1)=1.
* Otherwise let t=ord_7(s) in {2,3,6}. Require t|(a+1), v7(s^t−1)=1 and 7∤(a+1).

These follow from LTE and characterize v7(sigma(s^a))=1. The replay checks actual controls (s,a)=(17,5),(23,2),(29,6),(41,1); they are local controls, not candidate equalities.

## Fix the rest and invert the supplier

Write H=A s^a with s fresh, A containing the mandatory raised-core blocks and any other chosen nonsupplying blocks. Let S=sigma(A), d=3A−2S. In any actual E14 solution d>0: it is odd, and if negative, adjoining s only makes 2sigma(H)−3H exceed 7. The equality becomes

    2S sigma(s^a)−3A s^a=7.

For a=1 it forces the single rational value s=(2S−7)/d. For a>=2 the first s predecessor must be deficient, else the next residual is at least 2S>7. Thus s>2S/d. Multiplying the equation by s−1 gives J s^a=2S+7(s−1), with J=3A−ds>0; in particular s<3A/d=2S/d+1. Hence the only possible repeated supplier is

    s=floor(2S/d)+1.

Writing R_(a−1)=1+s+...+s^(a−1), the same exact identity gives

    J R_(a−1)=d+7.                                       (1)

Consequently R_(a−1) must divide d+7 and s^(a−1)<=d+7. This is a finite test of every exponent for each fixed A and includes the supplier's valuation restrictions above; it leaves arbitrary choices of A unresolved.

## Actual minimal-prefix control

Take A=5²·7⁴·89²·97⁴, using the first c>=2, e-even choices satisfying the raised-core c,e residue restrictions. Exact arithmetic gives

    A=42091957098930025,  S=62222717238639001,
    d=1830436819512073.

For a>=2, the forced base is 68, which is composite. For a=1, divmod(2S−7,d)=(67,1806167569969104), so the base is not an integer. Thus this particular prefix has no one-fresh-block completion at any exponent. The conclusion does not cover additional fresh blocks or other core exponents.

Replay `python3 e14-supplier-inverse.py` using integer arithmetic. It also checks the general residual form of (1) without assuming an equality. No witness is claimed.
