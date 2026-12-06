# Squarefree sparse-output controls

If odd squarefree N has 2,3-smooth σ(N), is divisible by H=1155, and has any further prime divisor p<384, it is semiperfect. Such p is in the ten-element list in `check.py`, and H·p is abundant because E=2304−6p>0. That file verifies a distinct proper-divisor representation for each excess; every multiple inherits semiperfection. The certificate also records an abundant semiperfect example with both further primes above 383 and a squarefree semiperfect example with two odd output primes. These are controls, not odd weird witnesses. Inputs with H absent, or with all further primes at least 431 and not containing the specific later pair, remain outside this claim.

Run `python check.py` with SymPy to replay. The finite input list is complete because p+1=2^a3^b≤384 bounds a and b by the loop ranges.
