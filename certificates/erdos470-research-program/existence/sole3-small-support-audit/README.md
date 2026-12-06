# Independent sole-output-3 small-support audit

Run, with SymPy installed:

    python enumerate.py > cores.txt
    python greedy.py > greedy.out
    python fallback.py > fallback.out

The first program enumerates all 21 primes p≤5000 with p+1 2,3-smooth. It fixes 3 (which is mandatory for abundance by the independent reciprocal-tail estimate), recursively includes or excludes other primes in order, and stops each branch on its first σ>2N crossing. Exact integer comparisons give 1,225 cores and no perfect prefixes. This audits the first-abundance count; it does not audit the 1,990 tail-eligible deficient supports.

The next two programs verify semiperfection independently of central-interval arguments. For each core the first four primes form a small squarefree base H, whose 16 divisors support a tiny exact subset-sum bitset. The algorithm greedily subtracts only divisors not dividing H until the remainder has a base representation; it then reconstructs that representation. All output certificates are checked for exact sum, distinctness and proper divisibility. The first pass certifies 1,218 cores; for each of the seven remaining cores the fallback reruns the greedy algorithm while skipping one previously chosen divisor, and all seven are certified. A semiperfect divisor implies every multiple is semiperfect. The result concerns these 1,225 finite-prefix cores, not all odd weird numbers or the tail-eligible supports.
