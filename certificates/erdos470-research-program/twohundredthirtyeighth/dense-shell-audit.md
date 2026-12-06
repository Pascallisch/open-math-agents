# Audit: dense-shell combinatorial seed and arbitrary powers

Let C>1 and 2/3<α<1 be fixed, and let S contain n≥x^α distinct odd primes in [x,Cx]. Put P₀=∏_{p∈S}p^{a_p}, a_p≥1. No distribution hypothesis on S is used. The claimed seed and grade-completion argument checks asymptotically for fixed C,α and the fixed amplification count below. It supplies a proper-sum center for P₀, not a general first-abundance or semiperfectness theorem.

## Disjoint reservoir and amplification checks

Pair adjacent sorted shell primes disjointly. A positive proportion of these pairs have gap O_C(x/n), since the sum of disjoint pair gaps is O_C(x). Integer-gap pigeonholing produces one gap d=O_C(x/n) on ≫_C n²/x disjoint pairs. For fixed s reserve s+1 families, each of size L≥c_{C,s}n²/x; choose c_{C,s} small enough that all reserved pairs and later anchors use less than half the available primes. Choosing one endpoint in each pair supplies a step-d interval of normalized span L.

At each amplification, partition the remaining shell into intervals of length L. Some box contains ≫_C nL/x primes, so its smallest and largest primes p<q have

    1≤δ=q−p≤L,       δ≫_C nL/x≫_{C,s}n³/x².

The final lower bound tends to infinity because α>2/3. These two primes are chosen outside all earlier ground supports. For a ground-set interval A+d[0,T], select exactly one of pc,qc for each ground coin c. The resulting sums are a translate of dδ[0,T]. An independent reserved pair family gives a translate of d[0,L], which joins consecutive dδ-spaced translates because δ≤L. One stage therefore multiplies normalized span by at least δ. Iterating s times gives normalized span

    ≫_{C,s} (n²/x)(n³/x²)^s.

Choose s so 2α−1+s(3α−2)>2; then this span is ≫x². All ground coins are distinct, use only shell primes, and have total exterior degree at most K=s+1. The entire ground set has O_{C,s}(n) coins.

Enough primes remain unused: the reserved families and anchors consume a controlled fraction of S. Since d=O_C(x/n), one residue class modulo d contains ≫n/d≫d unused primes. These primes exceed d, so their common residue is a unit modulo d. Prefix sums of d−1 of them cover every residue modulo d, at maximum cost O_C(dx). Intersecting the shifted step-d intervals leaves an ordinary interval of span d·(≫x²)−O_C(dx), still ≫x². For d=1 the residue stage is empty. The extra bare primes have degree one, so the degree and O_{C,s}(n) ground-size bounds remain valid.

## Proper-divisor grade completion

Order proper P₀ divisors by total prime-factor degree. The seed width ≫x² absorbs all unused degree-0, 1 and 2 divisors, each ≤(Cx)². For each fixed j=2,…,K+1, at least binom(n,j)−O_s(n) unused squarefree degree-j divisors remain, of total mass ≫_{C,s}x^j n^j. Since n²≫x, this mass absorbs every divisor of the next fixed degree, regardless of its prime powers. Thus all proper divisors through grade K+2 are processed. The seed need not leave a positive fraction of degree-one coins: its width already absorbs degree two.

For any next proper divisor D of degree j+1 with j>K, let s_D be its support size. If s_D≥3C√x, choose an unsaturated prime u (it exists because D≠P₀). Exclude u from the removable support and replace any two of the remaining distinct supported primes by u. The resulting at least binom(s_D−1,2) distinct grade-j divisors are each ≥D/(C²x), and their total is ≥D for large x. The exclusion of u accounts for the endpoint when u is already in the support.

If s_D<3C√x, fix any degree-three divisor t|D, possible because j+1≥4 at this stage. For every pair of distinct shell primes absent from D, the divisor Dpq/t has degree j and is valid in P₀. These predecessors are distinct and each is ≥D/(C³x). Since n≫x^α≫√x and n²≫x, there are enough of them for total mass ≥D. In both cases the predecessors are available: all grade-j divisors were already adjoined, and the seed has degree at most K<j. Thus the interval absorbs every proper divisor of the next grade, through the top proper grade Ω(P₀)−1. It never uses P₀ itself.

If the original seed interval is [A,B] and the ground-coin sum is Q, the completed interval is [A,B+s(P₀)−Q]. Hence g=max(A,Q−B,1) gives [g,s(P₀)−g], with

    g≤Q+1=O_{C,s}(x^{K+1}).

Moreover s(P₀)/P₀≥Σ_{p∈S}1/p≥n/(Cx), so s(P₀)≫P₀ n/x; this dominates the polynomial g. The core may contain arbitrary positive exponents a_p, as handled by the grade argument.

The conclusion does not itself place a first-crossing excess in this center or control a tail beyond P₀. Those are separate conditions.
