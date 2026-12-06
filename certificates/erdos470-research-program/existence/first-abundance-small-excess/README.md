# Strict p-layer margin: small-excess controls

Run from this directory (SymPy required):

    g++ -O3 scan.cpp -o /tmp/e470-small-margin-scan
    /tmp/e470-small-margin-scan > scan.out
    python check.py

The divisor-sum sieve enumerates all odd N≤8,000,000 with E>0 and checks strict deficiency of N/p for each distinct prime p. It finds 1,259 strictly primitive abundant numbers. The second script checks the subset-sum margin at every prime for the 196 of these with E≤2,000. All 196 have positive margin at their largest prime; 19 individual prime rows have nonpositive margin, all with nonempty intersection in the tested controls. The checked receipt records examples. This finite result does not settle any unbounded assertion.

A basic general observation: if a prime p|N exceeds E, the margin at p is either 1 or 0, and is 1 exactly when E is a sum of divisors of N not divisible by p. Indeed L=1 and A={0}. Thus in this range a positive largest-prime margin can be a direct small-divisor certificate rather than an independent density phenomenon. In particular, any abundant odd N of excess 6 with 3·5|N has a prime p>6, since numbers supported on 3 and 5 have index <(3/2)(5/4)<2; at that p, 6=1+5 certifies margin 1. The three excess-6 inputs in this bounded sample are 8925, 32445, 442365.
