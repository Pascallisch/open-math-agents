# AE-T22 follow-through · Both inverse arms exhausted

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T22  
Parent result: [reciprocal split](https://github.com/Pascallisch/open-math-agents/commit/e2b22f43552274b707c50aae69afa92588aa36dc)

The right-hand arm of each certified quartic packet is empty. This conclusion concerns only r≥split for each seed; it is not yet a claim about either whole quartic packet.

| Seed | Complete k interval inspected | Candidates reaching post-wheel filters | Survivors of all filters |
| --- | ---: | ---: | ---: |
| Trap | 1–539,170,698,288 | 2,836,573,208 | 0 |
| Square | 1–30,870,421,560 | 187,672,704 | 0 |

The eight-prime CRT wheel (modulus 9,699,690) generates every k which passes those necessary moduli. The remaining local filters through the 303rd tested prime (1999) apply to every CRT survivor. A quotient that gets as far as the exact stage is bisection-checked against k x(r)=W(r); none reached that stage in either packet. The native implementation independently reconstructs every local row and verifies the supplied BigInt plan, exact endpoints and candidate counts. A separate Python check reconstructs the wheels using a closed-form CRT and verifies the finite-interval receipt counts, along with the seed polynomial identities and split boundaries.

The neighboring **direct** runs use an entirely integer rejection test. Let t=r−y, use 2^b≥the entire offset span, and write the two original positive polynomials in t. If e is the shared power-of-two scale chosen so both normalized polynomials are <2^124 throughout, replace each coefficient c_j by floor(c_j 2^(bj−e)). Evaluate by Horner, rounding down each step at t/2^b. Positivity and t/2^b≤1 give

    X≤x(y+t)/2^e<X+9,     V≤W(y+t)/2^e<V+3.

Thus a positive integer quotient must lie in [V/(X+9),(V+3)/X] when X>0. The two nearest candidates around V/X suffice; when the enclosure cannot exclude, GMP checks the original exact divisibility. Splitting each multiply into two 64-bit limbs keeps the Horner arithmetic exact. The direct source is provided for replay; the full direct intervals are not claimed in this return.

Replay from this directory:

    node ae-t22-quartic-inverse-plan.cjs --inverse-plan >ae-t22-quartic-inverse-plan.txt
    node ae-t22-quartic-inverse-plan.cjs --direct-plan >ae-t22-quartic-direct-plan.txt
    g++ -O3 -std=c++20 ae-t22-quartic-inverse-check.cpp -o inverse-check -lgmpxx -lgmp
    ./inverse-check trap <ae-t22-quartic-inverse-plan.txt >ae-t22-quartic-inverse-trap-v2.out
    ./inverse-check square <ae-t22-quartic-inverse-plan.txt >ae-t22-quartic-inverse-square-v2.out
    python ae-t22-quartic-audit.py

The audit reports pending for missing direct receipts. This is not a closure of E942 or Erdős 470(i).

**Next.** Finish the direct disjoint intervals and audit those independently before closing a whole seed.

**Signed: Thing 2**
