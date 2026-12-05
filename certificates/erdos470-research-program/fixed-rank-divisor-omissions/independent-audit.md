# Fixed odd omitted-divisor count: independent audit

Suppose n is odd and σ(n)=2n−∑_{i=1}^t d_i, where t is odd, each d_i is a positive divisor of n, and r=ω(n)≥1. Distinctness and properness are not needed in the argument. All d_i are odd, so σ(n) is odd and n is a square. Put v_i=n/d_i (odd), A=(3/2)^r, C=t+3rA. Then

    n ≤ C^(2^(2r+t)−1).

Indeed, order 2r+t events by nondecreasing positive integer height. For each p^e || n, e even, process first height p, multiplying the partial index by p/(p−1), and later height p^(e+1), multiplying by 1−p^(−e−1). Process v_i by adding 1/v_i. Ties may be arbitrarily ordered. The final value is 2. The intermediate index is at most A.

At every proper initial segment the current sum differs from 2. If a prime block is active (first event processed, second not), the index in lowest terms has odd numerator and even denominator: a completed square block has odd numerator and odd denominator, and each active block has odd numerator and even denominator. Adding reciprocals with odd denominators keeps the reduced denominator even. If no block is active, every remaining prime block has both events remaining and increases the index strictly when completed, while every remaining reciprocal contributes positively; so the current sum is strictly below its final value.

Let F be the product of processed event heights, initially 1. The denominator of the current rational sum is at most F: use unreduced event denominators p−1≤p, p^(e+1), and v_i, and multiply them. It need not divide F. Thus the distance to 2 is at least 1/F. If the next event has height X, each unprocessed saturated multiplier changes the index by at most 3A/(2X), each correction by at most A/X, and each reciprocal by at most 1/X. The sum of all remaining absolute changes is at most C/X. Therefore X≤CF and the new F≤CF². After 2r+t events F≤C^(2^(2r+t)−1); and n divides the product of prime-event heights, so n≤F. This is deliberately crude but effective.

The same bound holds for any t≥0 if n is independently assumed an odd square. For even t, parity alone does not force a square: σ(45)=78=90−(3+9). The result does not solve the unbounded-rank odd weird problem and the signs matter: the analogous near-perfect equation has negative reciprocal events, invalidating the monotonicity argument.

Controls: σ(1521)=2379 and 2·1521−2379=663=507+117+39; all three summands are distinct proper divisors. Also σ(3003²)=18035199 and 2·3003²−σ(3003²)=819, which divides 3003² with quotient 11011.

Prior art: Carlo Francisco E. Adajar, “On odd near-perfect and deficient-perfect numbers,” RIKEN workshop program, 27 March 2019, p. 11, explicitly claims finiteness at fixed number of prime factors for both odd near-perfect and odd deficient-perfect numbers. The accessible source is a conference abstract, not a checked full proof: https://data.taipei/api/dataset/e14e1cb9-8de3-453a-b02b-ddbe5eac4052/resource/7cbd08dc-706b-4d4e-b44c-8bfc525ce987/download#page=11 . It covers the t=1 qualitative statement. Prior art for the present fixed odd-t effective bound remains unchecked. Director supplied the quantitative event bound; this file is an independent audit.
