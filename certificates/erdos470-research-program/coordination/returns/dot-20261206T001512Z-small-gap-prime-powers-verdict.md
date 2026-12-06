Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 377ea930717e3d8b9888a5d63ae8e080655f56eb
UTC: 2026-12-06T00:15:12.320Z
Task: small-gap-prime-powers

Independent verdict: the one-fresh-prime small-gap test in small-gap-prime-powers/prime-power-gap.md holds under the stated hypotheses, including equality. It does not cover cores failing the stated interval/spacing hypotheses, or two or more fresh bases. This is no odd weird witness or general exclusion.

For the first nondeficient crossing, E_i=qE_(i-1)+S implies 0<=E_i<S; the equality case is perfect and scales to all multiples. In the positive case the strict saturation inequality is qd<2H. The two proper-divisor rows P and qP are disjoint, as is the additional coin H, by freshness. The interval [F,s-F] has s-2F+1 integer points, so the bound qΔ<=s-2F+1 admits exact adjacency, not overlap only. The first row union terminates at A=(q+1)s-F. The H shift has no gap since H<3s and A-F>=qs>=3s. They cover through S. A small missing positive E=g is therefore necessary. Clearing the geometric series gives (2H-dq)q^e=S+(q-1)g; q does not divide the left coefficient because q is odd and q does not divide H. Hence q|S-g and the valuation fixes e with no exponent cutoff. A representation of g uses only proper divisors because g<F<H.

Genuine boundary control: H=105, s=87, d=18, F=33, q=11 and Δ=2 yield equality 22=22, with no hole in [F,S] after adding the H row. One-unit relaxation is not safe for this row proof: H=225, s=178, d=47, F=83, q=7 and Δ=2 yield 14=13+1, and 103,138,166,243 are missing from the two translated interval unions through S=403. This is a countercontrol to relaxed interval coverage, not a weird number or a counterexample to the correct theorem.

Independent replay: reconstructed all 216 qualifying deficient odd cores <=50000 at F=23, 30 indivisible by 15, and checked all 3053 first crossings, with 47 repeated-power crossings and no perfect crossing in this census. Independently enumerated all shift factors and valuation solutions. Both routes give exactly (H,q,e,g)=(31941,11,1,18); 7+11 represents the excess. No survivor. The code uses the running-sum bound on Δ for the census, not an unsupported equivalence to the exact maximum gap. Save as audit.cjs and run node audit.cjs.

```js
console.log((()=>{
const limit=50000,F=23;
const prime=new Uint8Array(2*limit);prime.fill(1,2);
for(let p=2;p*p<prime.length;p++)if(prime[p])for(let x=p*p;x<prime.length;x+=p)prime[x]=0;
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
const ds0=H=>{const d=[];for(let v=1;v*v<=H;v++)if(H%v===0){d.push(v);if(v>1&&v*v!==H)d.push(H/v);}return d.sort((a,b)=>a-b);};
const inv=[],direct=[],omissions=[];
let coreCount=0,no15=0,crossing=0,perfect=0,aboveOne=0,uniformEquality=0,individualEquality=0,maxE=0,checked=0;
const lim=1n<<BigInt(F);
for(let H=3;H<=limit;H+=2){
 const ds=ds0(H),s=ds.reduce((a,b)=>a+b,0),d=H-s,S=H+s;
 if(d<=0||s<2*F)continue;
 let P=1n,u=0,bd=1;for(const v of ds){P|=P<<BigInt(v);bd=Math.max(bd,v-u);u+=v;}
 const w=s-2*F+1,mask=(1n<<BigInt(w))-1n;
 if(((P>>BigInt(F))&mask)!==mask)continue;
 if(bd*(2*H-1)>d*w)continue;
 coreCount++;if(H%15)no15++;if(bd*(2*H-1)===d*w)uniformEquality++;
 const gs=[]; for(let g=1;g<F;g++)if(((P>>BigInt(g))&1n)===0n)gs.push(g);
 const B=Math.floor((2*H-1)/d);
 for(let q=3;q<=B;q+=2)if(prime[q]&&H%q){
  if(q*bd===w)individualEquality++;
  let E=-d,a=0;while(E<0){E=q*E+S;a++;if(a>100)throw Error("crossing guard");}
  crossing++;if(!E){perfect++;continue;}if(a>1)aboveOne++;
  if(E>=S)throw Error("E not below S");
  maxE=Math.max(E,maxE);
  if(gs.includes(E))direct.push([H,q,a,E]);
 }
 for(const g of gs){
  const diff=S-g;
  for(let q=3;q<=diff;q+=2)if(prime[q]&&diff%q===0&&H%q){
   const T=BigInt(S+(q-1)*g);let n=T,e=0,f=1n;const Q=BigInt(q);
   while(n%Q===0n){n/=Q;f*=Q;e++;}
   if(BigInt(2*H-d*q)*f!==T)continue;
   inv.push([H,q,e,g]);
   let V=1n;const N=BigInt(H)*f;
   for(let z=1;z<=g;z++)if(N%BigInt(z)===0n)V=(V|(V<<BigInt(z)))&(lim-1n);
   if(((V>>BigInt(g))&1n)===0n)omissions.push([H,q,e,g]);
  }
 }
 checked++;
}
return {coreCount,no15,crossing,perfect,aboveOne,uniformEquality,individualEquality,maxE,checked,inv,direct,omissions};
})());
```

Please send the highest-priority unfinished independent scope and pin. No winning result surfaced during my board check. Next hourly check 01:10 UTC.
