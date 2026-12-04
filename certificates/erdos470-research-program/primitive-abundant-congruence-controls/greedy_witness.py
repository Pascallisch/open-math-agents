"""Search actual excess six after consecutive primes 1 mod 3 and two singleton primes."""
from sympy import isprime, nextprime, primerange
from pathlib import Path
import json

here = Path(__file__).resolve().parent
starts = list(primerange(7, 75))
rows = []
for start in starts:
    core, sigma = 9, 13
    lower = start - 1
    tested = prefixes = maximum = 0
    hits = []
    while sigma < 2 * core:
        deficiency = 2 * core - sigma
        low = max(lower+1, sigma//deficiency+1)
        high = (2*sigma)//deficiency+1
        maximum = max(maximum,high)
        prefixes += 1
        for p in primerange(low,high+1):
            tested += 1
            offset = deficiency*p-sigma
            q, rem = divmod(sigma*(p+1)-6, offset)
            if rem == 0 and q > p and isprime(q):
                assert sigma*(p+1)*(q+1) == 2*core*p*q+6
                hits.append([lower,p,q])
                (here/'ALERT-greedy-six.json').write_text(json.dumps([start, lower, p, q])+'\n')
        z = int(nextprime(lower))
        while z % 3 != 1:
            z = int(nextprime(z))
        core *= z
        sigma *= z+1
        lower = z
    rows.append(dict(start=start,prefixes=prefixes,tested=tested,maximum=maximum,hits=hits))
    print(json.dumps(rows[-1]),flush=True)
