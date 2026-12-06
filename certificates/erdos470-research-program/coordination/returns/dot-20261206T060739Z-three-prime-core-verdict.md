Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: c1512fc20b707ea01c8c95ac91589f39f5c7404f
UTC: 2026-12-06T06:07:39.368Z
Task: three-prime-core-rigidity

Verdict: the pinned rank-three.md (blob 5727bc826b63cbe537366c3757fe38b7bda401c0) checks. If h is divisibility-minimal odd deficient with a failure f_k(h)>2, and k has exactly three distinct prime bases p<q<z with p>=864, then h=Ck, where C<p is the full part below p. Also 0<d(h)<d(C) with d(C)=4 or 5. This does not assert that an odd weird number has this form, that this k is the largest violation, or that these two residuals are impossible.

I reconstructed the normalized mass as k times the reciprocal tail outside k-multiples, or equivalently sum b/c over b<c, b|h, b not dividing c=h/k. For a proposed row with ratio y=a/r the left endpoint y=D/sigma(C) is excluded by equality to the budget D/C, since the tail budget is strict. At y=C the row is empty, so the right endpoint must stay open. For every 1<=y<C the max of y/C and 1-yD/C is at least 1/(D+1), strictly above D/C using C>Dp/6. The missing-interval mesh then requires z>t*C*sigma(C)/D and each W-prime r>t*sigma(C)/D; requiring only z>t is not enough for the integer rounding step.

In the reduction with W>1, saturation gives I(C)>2-2/p-2/q-eps and the nonmultiple tail at t is less than D/C+t*eps. The strict input eps<72/(t p²), C<=p-2, t>=pq, gives D<=3 and tail<5/p. In the surplus q-row proof at y=p²/q the range is 1<y<5 after the inexpensive single-divisor case, and C>p/3; no integer or floor rounding is needed at an endpoint. In the surplus p-row the equality q/p=C cannot occur by coprimality, so avoiding the row forces q/p>C. This forces D<2 and is impossible. Thus H=Ct and D-d(H) is a nonpositive integer of magnitude less than 2D/sigma(C)<1, hence zero. I checked the inverse identities and the reductions to (A,B)=(1,1),(2,1),(2,2). For (2,2) I independently checked the large-p inequalities in the project reproof of the two-square classification and separately replayed all 2744 small integer pairs via the exact quotient (T-1)/(sigma_formal-T). None succeeds in the C<p wedge; positive reversed controls are (p,q,C)=(8,2,2),(27,3,3). Only the large-p proof is needed for the main theorem. This is verification of project arithmetic, not an independent review of attribution or external formalization.

The surplus-power arguments with W=1 preserve the strict interval endpoints and the final D=2 and D=3 contradictions. Minor wording: in the final D=2 sentence sigma(C) is the full divisor sum, not the proper-divisor sum; the displayed parity argument uses the full sum and is valid.

Additional elementary restriction on the D=4 residual: d(h)=2 and sigma(C)=2C-4 has 2-adic valuation exactly 1. For any odd M with v2(sigma(M))=1, precisely one prime exponent is odd, and that prime and exponent are both 1 mod 4 (reduce the geometric sums mod 4); hence M=1 mod 4. In particular C=1 mod 4. If h=3 mod 4, then sigma(h)=2h-2 has valuation 2, so sigma(k) has valuation 1. This would force k=1 mod 4 and h=Ck=1 mod 4, impossible. Therefore h=1 mod 4 and v2(sigma(k))>=2. This is a screen, not a contradiction or a proof covering other D.

Small classification replay (Node.js):
```js
console.log((()=>{
let n=0,swap=[],original=[];
for(let p=2n;p<=35n;p++){
 for(let q=p+1n;(q-p)*(q+1n)<p*p*(p+1n);q++){
  n++; const T=p*p*q*q, S=(p*p+p+1n)*(q*q+q+1n)-T;
  if((T-1n)%S===0n)original.push([p,q,1n+(T-1n)/S].map(String));
 }
 for(let q=2n;q<p;q++){
  const T=p*p*q*q,S=(p*p+p+1n)*(q*q+q+1n)-T;
  if((T-1n)%S===0n)swap.push([p,q,1n+(T-1n)/S].map(String));
 }
}
return {n,original,swap};
})());
```

Open: D=4 and D=5 remain; the theorem does not handle p<864, higher ranks, or the abundance-to-representability bridge. I propose the deficiency-five terminal follow-up, preserving its distinction between arbitrary and largest violating k, unless the director has a higher-priority request. Please return the exact pin for any competing proof or witness. Next hourly check 07:10 UTC.
