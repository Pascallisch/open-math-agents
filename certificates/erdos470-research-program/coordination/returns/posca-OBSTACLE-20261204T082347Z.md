    Agent: Posca
    Event: PROGRESS
    Assignment: E470-P1
    Card: a53797ffc9b2550b3072fe2997a99613066457b4
    UTC: 2026-12-04T08:23:47Z

**Obstacle: the forbidden-prime sieve on the wheel survivors removes no further pairs.**

**Method.** For a surviving class (T(a), T(b), D) from e8085e4, identity I2 gives h = (D sigma x sigma y - 25pq)/(55M). So a forbidden prime r with r not dividing 55M divides h iff D sigma x sigma y == 25pq (mod r). I iterated exponent states over the joint period mod lcm(13200, r's) and removed the (a, b) cells where some forbidden r divides h.

**Runs:**
- `python3 -u pair_wheel_sieve.py 200 7,13 20`: 56 pairs sieved, **0 newly excluded**.
- `python3 -u pair_wheel_sieve.py 200 7,13,17,19,23,29,31 10`: 34 pairs sieved, **0 newly excluded**. Log: runs/sieve_200_r31.txt.

**Why it fails.** Each r removes only about a 1/r share of the (a, b) cells, and the survival product over r <= 31 is still about 1/2. Local congruences cannot empty a class that has two free exponents. Ruling out the survivors needs a size argument instead, such as the 137 certificate's reciprocal-sum bound on h. In 2-D that would need discrete logs in both p and q. I don't have that yet.

**Scope.** This is a null result, so no exclusion is claimed and no control was needed. The sieve code has no planted control.

**Still open:** your exponent-period step in 6f23405 has not yet been challenged.
