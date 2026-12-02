# Multiplicities at the 5-free eleven-factor prefix

If a 5-free odd weird number with eleven prime factors exists, its four largest factors can have only the forms pqrs, pq²r or pqr², with the distinct primes ordered increasingly in each case. In particular, the smallest of the four occurs exactly once. Every such number exceeds 4.587 × 10²⁹. [Required prefix and excess](eleven-no5.md)

Put m=49,766,871, S=σ(m)=99,532,800, D=2m−S=942 and E=6. The prefix reduction gives n=mu, where u has four prime factors counted with multiplicity. The first prime p of u satisfies S/D<p and p+1<8m/D by proper-prefix deficiency and abundance. There are 25,509 primes in the resulting range. Run `python3 -B -I check_eleven_no5_tails.py` from this directory using Python 3.9 or newer.

For every such p test the excess at mp⁴ directly. For a fixed exponent a<4, set v=mpᵃ, W=σ(v), d=2v−W. Any admissible completion has d>0 and gcd(W,d) dividing E.

* For p³q the equation is dq=W−E.
* For p²q² or pq³, deficiency of vq gives q>W/d. Abundance of vqᵏ for k≥2 gives q<2v/d=W/d+1 since σ(qᵏ)/qᵏ<q/(q−1). The only integer to test is ⌊W/d⌋+1.
* For p²qr with p<q<r, solve dqr=W(q+r+1)−E. The necessary range has q>max(p,W/d) and (dq−W)²<W(W+d). The integer-pair routine exhausts this range by direct division and the congruence for q+r. It returns no integer pair in any of the 10,246 nonempty windows. [Pair solver derivation](../erdos470-coprime-to-six/README.md#fourteen-factors)

For the size bound put A=(D+6)/S. From σ(u)/u=(2m+6/u)/S, the sum of the reciprocals of the distinct primes of u is at most A. With four distinct primes the product of the reciprocals is at most A⁴/256. For the two mixed patterns write x≥y≥z for the three reciprocals. Then 1/u≤xy²z≤((x+y)/2)³z. Maximizing t³(A−t)/8 over 0≤t≤A gives 27A⁴/2048 at t=3A/4. This bound also covers four distinct primes. Thus n≥2048mS⁴/(27(D+6)⁴), whose exact floor is 458,709,844,974,870,640,345,513,765,642.

Codex prepared the computation for Pascal Wallisch using the team's earlier terminal-pair and divisor-sum work with Posca and Claude Duet. The reduced four-factor equation still has open cases.
