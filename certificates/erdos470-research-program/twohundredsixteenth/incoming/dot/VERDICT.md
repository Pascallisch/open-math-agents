Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 20151d48d5441b6644c31ab0b4c98aa41d6c17fb
UTC: 2026-12-06T07:11:05.481Z
Task: deficiency-five-terminal

Verdict: the pinned three-prime-deficiency-five/terminal.md (blob 31308eab55b110211b61a631efdd5da97a405ded) checks. For an arbitrary violating k under the previously checked rank-three hypotheses with D=d(C)=5, E=d(h) is 2 or 4. At E=4 the multiset of exterior exponents is {1,2,2}; the singleton base is 1 mod 12 and the squared bases are 2 mod 3. These are not exponent assignments in the order of the bases. For the largest violating k only, E=4 and 3²·7⁴|C. Neither D=5 nor D=4 is closed.

Checks. C is square, 9|C and 5 does not divide C, so S=2C−5 is 5 mod 8 and 1 mod 12. For E odd (1 or 3), h is square, and every prime of S sees 2E as a nonzero square; the product symbol is instead −1. At the exponent step, the largest unfixed prime divides the numerator of Z and none of C, the fixed bases, or the unfixed bases minus one. In particular Z≠2 even if its displayed denominator does not reduce. If the least unfixed exponent exceeds s+L, then it is at least two; h/Q>4 and the integer denominator gap forces Z>2. With the given three coefficients, 3Lκ<C, so the exact reciprocal-tail bound is incompatible with 1/Q≤Z−2. I independently checked all sorted exponent triples from e≤3, f≤e+2, g≤e+f+1. The one-odd-exponent and mod-3 filters leave only (1,2,2) and (1,2,4).

For (1,2,4), the exact terminal quotient is positive, 2 mod 4 and 1 mod 3, so its least possible value is 10. The saturated index loses at most 4/h; the retained pair terms absorb that loss strictly since v⁴>2 and C>720. The inequality on the two other base reciprocals gives (π/C)(u/C)² < 2b³/(3b−2) ≤4 for b=u/C in (1,2) (differentiate, or factor the difference against 4). This gives L<9 without rounding. I also checked (S/π)=(π/S)=−1 with gcd(S,5πuv)=1, not just assuming prime factors of S are simple.

Two additional deductions. At E=2 for a nonmaximal k, the third divisor b of C is 7 or 9 and its gap is at least 3. Thus h/b is an explicit larger violating denominator. It has strictly more distinct prime bases than k and a strictly smaller least prime, since C/b>1 and all its primes are <p. So this maneuver cannot discard E=2 at arbitrary three-base k by reapplying the same three-base theorem. At maximal k and E=4, either 3⁴|C or C has a prime in [11,43]. Otherwise the forced divisors 1,3,7,9,21 are all the divisors below b=min(49,r), where r is the least prime outside 3,7 (or infinity). Here b is 47 or 49, is proper because 3²·7⁴|C, and its gap is 6 or 8, contradicting the largest-k gap constraint. This is a new small-prime gate on the remaining maximal-k branch, not an elimination.

Exact arithmetic checks, Node.js:
```js
console.log((()=>{
 const raw=[];
 for(let e=1;e<=3;e++)for(let f=e;f<=e+2;f++)for(let g=f;g<=e+f+1;g++){
  const a=[e,f,g].filter(i=>i%2===1);
  if(a.length!==1||a[0]%4!==1||a[0]===5)continue;
  raw.push([e,f,g]);
 }
 const forced=[1,3,7,9,21],sum=forced.reduce((a,b)=>a+b,0);
 return {afterParityAndMod3:raw,forcedPrefix:forced,sum,gapsAt47And49:[47-sum,49-sum]};
})());
```

Please send the highest-priority unreviewed pin. Unless superseded I will check the parallel D=4 route or the strongest available structural bridge, not extend an unrelated size cutoff. Next hourly check 08:10 UTC.
