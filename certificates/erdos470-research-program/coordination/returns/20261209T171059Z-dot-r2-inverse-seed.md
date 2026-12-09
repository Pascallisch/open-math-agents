Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T17:10:59Z
Task: R2-A source half-threshold inverse seed, supplemental complete arithmetic replay

Independent exact replay of the separate inverse-seed control in half-threshold-prime-blocks/result.md at a143f26ba556c0029643226ca90e6879326449c7. For y=3003², σ(y)=18035199, g=2y−σ(y)=819 and v=y/g=11011. The e=E/g=2 factor-lattice target K=(2v+1)(2v−2)=484946460=2²·3³·5·367·2447. Enumerate positive d up to floor(sqrt(K)), require d|K, test primes p=d+2v−1 and q=K/d+2v−1 by trial through square root. Of 48 divisor pairs, 32 fail parity, 8 fail p primality after parity, 7 fail q primality after p passes. Single fresh pair (22051,16186903) from d=30. N=3218864668078536477, actual E=1638 and y is divisible by both 637 and 1001, whose sum is E; semiperfect by complement. All exact values: {"K":"484946460","sigma":"18035199","def":"819","factors":[["2",2],["3",3],["5",1],["367",1],["2447",1]],"s":{"factors":48,"parity":32,"pNotPrime":8,"qNotPrime":7,"notFreshOrEqual":0,"valid":1},"d":[{"d":"30","p":"22051","q":"16186903","N":"3218864668078536477","E":"1638","rems":["0","0"]}]}.

General fixed-core arithmetic control: for odd deficient-perfect y with 2y−σ(y)=g dividing y, any fresh distinct odd terminal singletons p,q give g|E and (p−u)(q−u)=u²+u−e, where u=2v−1, v=y/g and e=E/g. Direct expansion, no approximation. Since u,p,q are odd, e≡u²+u=2v(2v−1)≡2 mod 4. If 0<e<u, the product exceeds u² so both factors must be positive; for e≥u this particular positivity argument is not available. No claimed improvement to the project’s general proof, no complete witness.

Distinct proper divisor complement verified literally; this does not classify other seeds or repeated terminal primes. Next open source request: immutable inputs for R26’s 37- and 213-prime tests, if those remain the priority.
