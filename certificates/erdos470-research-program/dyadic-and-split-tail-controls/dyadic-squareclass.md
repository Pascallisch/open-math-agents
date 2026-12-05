# Dyadic obstruction to an exceptional squareclass

Suppose $A,B,m$ are positive integers, $\gcd(A,B)=1$, $B$ is even, $U$ is an odd square, and
$$
 B\sigma(U)=AU+m.
$$
Write $b=\nu_2(B)\ge1$, and let $d=\operatorname{sf}(Am)$ be the positive squarefree part. Then $A,m$ are odd and $\sigma(U)$ is odd. Thus $\nu_2(AU+m)=b$ exactly. Division by the odd $A$ gives the necessary congruence
$$
 U\equiv -m/A+2^b\pmod{2^{b+1}}.
$$
Write $Am=d g^2$. The modular ratio $m/A=d(g/A)^2$ is congruent to $d$ modulo 8 (and modulo 4), since $g/A$ is an odd unit. An odd square is 1 modulo 8. Consequently
$$
\begin{array}{c|c}
b & \text{necessary class of } d \\\\
\hline
1 & d\equiv1\bmod4\\
2 & d\equiv3\bmod8\\
b\ge3 & d\equiv7\bmod8 .
\end{array}
$$
For the first row use modulus 4 only; $U+m/A\equiv2\bmod4$. The other two rows use modulus 8, with right sides 4 and 0 respectively. These classes are also sufficient for the *single dyadic square-residue test* above, since at modulus $2^j$ for $j\ge3$ the odd square classes are exactly the units congruent to 1 modulo 8. They are not sufficient to satisfy the divisor-sum equation.

For an exact excess $E>0$ at an odd deficient core $X$ and fresh odd square tail $U$, set $h=\gcd(2X,\sigma(X))$, $A=2X/h$, $B=\sigma(X)/h$, $m=E/h$. Then $h\mid E$, and $d=\operatorname{sf}(2E\operatorname{sf}(XU))=\operatorname{sf}(Am)$: the two arguments differ by the rational square $h^2\operatorname{sf}(X)/X$. If the exceptional negative quadratic conductor is an odd prime $v$, then $d=v$ and $v\equiv3\bmod4$. Thus $b=1$ excludes every such prime conductor, $b=2$ allows only $v\equiv3\bmod8$, and $b\ge3$ allows only $v\equiv7\bmod8$. These conditions are independent of the number of fresh blocks and their exponents. They require a square tail, as holds in the earlier sufficiently distant fixed-squareclass setting.

For $X=40005$, $b=10$. The entire exceptional conductor 3 square-tail lane is therefore impossible, at every excess with that conductor, not just the proposed $E=240030$. In fact $m\equiv1\bmod8$ since $A=13335\equiv7\bmod8$. The team's fully factorized successor-15 control supplies all required old outputs at that conductor and shows why character and output tests by themselves missed the contradiction. It is a deficient prefix, not an exact candidate. Conductor 23 passes the dyadic conductor classification. Its distributed split-output control also passes the explicit simultaneous lift, so additional information is required there.

Credit: Team Existence found the exceptional-3 obstruction while testing its mixed-supplier control, then excluded the full variable-excess conductor-3 lane over 40005. The director derived the general normalized table and exact dyadic residue. Team Existence independently verified the normalized table. The exact table replay checks necessity and sharpness of the dyadic residue test, not of the arithmetic equation.

In the $X=40005$ high-gap setting $E>79872$ and all new primes exceed $E$, so $13\nmid U$. Reducing $B\sigma(U)=AU+m$ modulo 13 gives $m\equiv3U\pmod{13}$, a nonzero square if $U$ is square. The earlier observation $(v/13)=1$ combines with the new $v\equiv7\pmod8$. The only allowed unit classes modulo 104 are therefore $23,55,79,87,95,103$. In particular $7$ fails the earlier modulo-13 condition and $23$ is the least conductor passing both. These are not sufficient conditions.
