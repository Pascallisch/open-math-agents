# Unrestricted terminal checks at the closest deficient triple

Use the triple (23,761, 1,327,561, 728,549,539) from [the six-prime calculation](WITH-SEVEN-SIX-TAIL.md). With its normalized coefficients a,b, the fourth new prime u must give x=au−b(u+1)>0. Put c=au, h=b(u+1), and K=ch−x. The final two primes must obey

    (xv−h)(xw−h)=K,     u<v<w,     v≡w≡1 modulo 6.

There are 18,605 eligible prime values of u with x≤10¹². The generator emits them in increasing order. For every u, trial factoring K gives a decomposition whose product the checker verifies. It forms divisors from every exposed factor and tests both coordinates by exact division. The smaller divisor j=xv−h is positive and satisfies j²<K. The larger one yields w=(h+K/j)/x.

The computation identifies 120,580 divisors in total. For **1,419** of the 18,605 values of u, every factor passes a primality test. In each of these 1,419 cases the divisors cover every possible v and w, without a magnitude bound, and there is no ordered integral completion. The remaining u receive partial divisor checks. The SHA-256 of the fully factored u values, encoded as decimal numerals each followed by one newline, is `46763ca149558c77f86ba8416a50f0b858f9b55d9d56c3d0464189d28d2220e6`.

Run from this directory with python-flint and assertions enabled.

    python -B with_seven_extend.py --rows | python -B with_seven_factor_stream.py

Codex prepared this calculation for Pascal Wallisch.
