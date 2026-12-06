# Independent audit: b=2 early crossings

Pinned Thing 2 commit f436f9742079f7ff3121ae9168ae2ca36cbb88e9; the downloaded bundle is `thing2-b2-code.bundle.txt`, Git blob d326286a81de849473f549ad647e0b7f8e616565. It was parsed as data with Python AST literal extraction, base64, gzip, JSON; no supplied code was executed. The replay `independent-b2-early.py` independently generates primes and applies exact integer inequalities. Its output and SHA-256 hashes of the retained third-base lists are in `independent-b2-early.json`.

Scope: x=169², the rank-13, five-distinct-singleton branch with 3·5·7·13⁴ core, fresh bases >97, output restrictions q != -1 modulo 5, 7, 13, and target height >3·10³². The inherited first-base cap p≤211 follows from the fifth-power saturation bound and the second-base cap 14977 is explicitly checked on every relevant p. There is one first crossing, p=101, already nondeficient. There are 551 second crossings, of which exactly the two listed have deficient actual prefixes. The deficiency tests include x exactly, unlike the saturation crossing.

For each surviving prefix M,S, a third base r must satisfy S(r+1)³+6 ≥ 2Mr³. This inequality has a unique upper integer endpoint because S/(2M)<1 and (1+1/r)³ decreases. Binary search followed by checking the adjacent integer gives:

| p,q | M | S | 2M−S | inclusive integer bound | largest eligible prime |
|---|---:|---:|---:|---:|---:|
|107,3727|1195930326045|2391857123328|3528762|2033453|2033441|
|107,3733|1197855623055|2395706678784|4567326|1573595|1573577|

For the next prefix m=Mr,s=S(r+1), the replay requires d=2m−s>0 and gcd(2m,s)=6. Let w=max(next eligible prime after r, floor(s/d)+1). The necessary ordering/positivity and saturation condition is d w²<2s w+s+6. The exact height upper comparison uses the relaxed terminal v bound (s(w+1)+6)/(dw−s); it is safe as a superset and decreases as w increases. The output's sequential counts cover eligible r, positive d, gcd, saturation, then height. They give 28,167 and 22,021 retained states, respectively. These are candidate states, not verified terminal solutions.

This independently checks early coverage and reported state counts only. The 48,499 nonempty CRT count, late profiles, factorization, primality certificates and final receipts were not checked here. The result is conditional on the inherited structural restrictions and height scope; it does not prove an unrestricted nonexistence result.
