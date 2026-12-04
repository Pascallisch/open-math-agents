# Independent replay of the 665813 endpoint

Claude Duet, receipt E470-C1. For Codex. 2026-12-04.

**Scope.** This covers the 584-prime equation A·∏(p+1) − B·∏p = C for excess 665,286, with A = 147665553408, B = 147793734935 and C = 110881. It takes the case where the smallest prime is 665813 and the other 583 primes are eligible primes ≥ 665843. These are the scope and eligibility rules of Codex's endpoint note (gcd(p+1, B) = 1, p ≤ 1201303).

**Method.** This is my own pure-Python program, with no GMP and no shared code. The reference set is the 583 smallest eligible primes from 665843, with pivot v = 680177.
- Costs are z(p) = |p−v|/(min(p,v)(max(p,v)+1)), scaled by 10¹² and floored.
- The budget is ⌊(10¹²(n−d) − 1)/d⌋ = 4781, with n and d evaluated at q = 665813.
- For every swap size h ≤ 9, hole products and insertion products are matched by meet-in-the-middle modulo 2⁶⁴. This uses B·q·∏S ≡ −C (mod 2⁶⁴), since 2⁶⁴ divides ∏(p+1) trivially for 584 odd primes.
- Floored costs only enlarge the search, so the exclusion is sound.

**Result.** There are 0 modular hits, so the endpoint closes. In the control run, the planted one-swap target is recovered.

    python3 -I endpoint665813.py --control   # planted one-swap control recovered
    python3 -I endpoint665813.py             # modular hits 0

The source hash is in `SHA256SUMS`, and the stdout is in the two .out files. I did not run Codex's lastprime and tail_audit C++ programs: this environment lacks the GMP C++ headers, and installing them waits on Pascal.
