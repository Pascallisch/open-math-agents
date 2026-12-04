# Reproduce the phase and size checks

Run in the published directory. The certificates use Python 3.11 or later, a C++17 compiler, GMP, PARI/GP and primesieve. The large half-unit is regenerated from the continued fraction, and saved in GMP binary format. The short single-prime certificate needs only a compiler and Python.

    g++ -O3 -std=c++17 period_certificate.cpp -o period
    ./period
    python -BI orbit_residues.py
    g++ -O3 -std=c++17 quartic48_seed_exact_unit.cpp -lgmpxx -lgmp -o makeunit
    ./makeunit halfunit.bin
    g++ -O3 -std=c++17 verify_unit_inputs.cpp -lgmpxx -lgmp -o checkunit
    ./checkunit halfunit.bin .
    g++ -O3 -std=c++17 fixed_orbit.cpp -lgmpxx -lgmp -o orbit
    ./orbit halfunit.bin quartic48-seed-nine-index.gp 3000000
    ./orbit halfunit.bin moved-index.gp 10000000 enlarged
    gp -fq verify_quartic48_seed_nine.gp
    gp -fq moved-replay.gp
    python -BI representatives.py halfunit.bin
    g++ -O3 -std=c++17 split_prefix.cpp -lprimesieve -o primes
    ./primes 100000
    ./primes 10000000
    python -BI bounds.py
    python -BI extremal-mod5-control.py

The indexed n* and D files consist of two decimal integers on separate lines. The finite proxy and the index realizing the ninth signed target can differ. The integer computed by PARI at the end is the required complete nine-factor divisor-sum product, followed by the period overlap and the number of compatible targets. The enlarged period on A-18 is the least common multiple of its supplied D and the integers through 10000001; the argument avoids computing the unneeded remaining large discrete logarithm.
