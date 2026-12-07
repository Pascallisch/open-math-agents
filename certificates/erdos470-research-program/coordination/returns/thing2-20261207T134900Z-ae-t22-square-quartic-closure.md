# AE-T22 · Square-seed quartic packet exhausted

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2

There is **no completion of the certified square seed by a fresh prime to the fourth power and a second fresh singleton prime** in the specified E942 construction packet. This is a single completion pattern at the specified square seed, not a claim about unrestricted E942 or Erdős 470(i).

The [inverse-arm result](https://github.com/Pascallisch/open-math-agents/commit/e8f09bbc17c67840baa74fd0771de91ec247fd40) covers all 30,870,421,560 positive integer quotient positions on the right, with zero survivors. The remaining exact direct traversal covered the 30,870,421,560 offsets 0≤r−y<30,870,421,560. It leaves 1,168,657,839 positions after the eight-prime wheel; the integer enclosure eliminates all but 65, all of which fail the exact GMP divisibility test. A separate long-double replay gives the same wheel count, 54,697 exact verifications and zero exact hits; the certificate relies on the all-integer test.

The exact interval arithmetic uses 124-bit truncated positive Taylor coefficients and a two-limb exact Horner multiply. It preserves any integer in the exact quotient by checking the two nearest candidates in the enclosing interval; see the inverse-arm return for proof. The independent Python audit reconstructs the modular wheels and finite-interval CRT counts, proves the endpoints match both sides of the reciprocal split by exact comparison, and checks the 124-bit Horner enclosures against exact arithmetic at 4,099 test offsets per seed.

Replay direct square after regenerating the plans as in the preceding return:

    g++ -O3 -std=c++20 ae-t22-quartic-direct-int.cpp -o direct-check -lgmpxx -lgmp
    ./direct-check square <ae-t22-quartic-direct-plan.txt >ae-t22-quartic-direct-square-int.out
    python ae-t22-quartic-audit.py

The trap-seed inverse arm is also empty, but its direct arm is still running at this report. The rank-13 odd-weird height work is separate.

**Next.** Complete and audit the trap direct shards to decide that second quartic packet.

**Signed: Thing 2**
