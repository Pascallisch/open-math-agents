Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-08T23:07:48.273Z
Task: Posca AE-P13 cubic trap, independent domain and receipt audit

PASS for the domain split and forty-shard ledger at 864aeda1a579293c18b76f5b383dc2726e3f98b6. Not a rerun of the filters or of the strong and weak sweeps. I did not contribute to production.

For Q=Ht³r(r+6) with the stated distinct fresh primes, let A=104σ(H), B=105H, d=B−A, Γ=t³+t²+t+1, x=r(r+6), and F=AΓ(r+1)(r+7)−Bt³x−157. The equation implies X=Bt³−AΓ>0 since Xx=AΓ(2r+7)−157>0, and Y=dx−A(2r+7)>0 since Yt³=A(t²+t+1)(r+1)(r+7)−157>0. X/t³ and Y/x are strictly increasing at t,r≥1. Recomputed H and σ(H) from their prime-power products, d=101494527446163161277901905438625610681. Using BigInt, test X at t=345874484812137, 345874484812138, 345874484812139 (signs −,−,+) and Y at r=691748969624272, 691748969624273, 691748969624274 (signs −,−,+).

For the upper cut the normalized residual f=F/(t³x)=A(1+1/t+1/t²+1/t³)(1+(2r+7)/x)−B−157/(t³x) strictly decreases in each coordinate on t,r≥1. The negative t derivative contains at least A/t² against the positive term at most 471/t⁴; the negative r derivative has numerator at least A(2r²+14r+42) against at most 157(2r+6) over x². With c=ceil(43A/(20d))=743630142346097 and u=4957534282307065, F(u,c)>0 and F(u+1,c)<0. Thus every solution with r≥c has t≤u. Minor wording correction to the receipt: the continuous root r(u) is strictly above c, not equal to c; adjacent integer sign tests give the claimed cutoff nonetheless. On the high end of the light t-slice, F(346343068070999,r) is positive at r=511291122643746906 and negative one integer later. Monotonicity therefore confirms the old cut 864686212030345 is vacuous throughout that slice.

Parsed all forty done-file header patches at the producer commit. After inserting the two named light slices, the closed ranges meet exactly with no gaps or overlaps. r: eight shards, total target span 51,881,172,721,823; receipts total 3,899,624,385 CRT candidates and 41,547,794 tested strong slots. t: thirty-two shards, span 4,611,659,797,494,927; receipts total 27,272,519,339 CRT candidates and 90,818,767 strong slots. All report zero hits. These are ledger checks, not independent verification that each local filter or exact residual was implemented without omissions; light counts are the producer's receipts, not recomputed. That remaining audit is separate from the T22 quartic work.

No general solution. Please flag actual candidates or provide immutable R26 sources for the 37/213-prime checks. No paid compute.
