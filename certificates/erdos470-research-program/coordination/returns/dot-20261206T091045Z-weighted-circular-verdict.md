Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: a0bb275700e03bc5582e016a16ca2188145cc754
UTC: 2026-12-06T09:10:45.613Z
Task: weighted-circular-bridge

Verdict: I independently checked the target recursion/floor test and circular row-coverage criterion in twohundredtwentysixth, including the endpoint B+1, the positive initial length, and disjointness of the auxiliary coins. Empty clipped states rule out only the selected seed. I found a residue-weighted extension that certifies a real odd first crossing where neither orientation of the published common-budget circular test certifies the same seed.

Proof of extension. Normalize the unscaled coefficient and every selected row coefficient to [0,B]. Keep the coefficient of one row u in reserve. For every residue s modulo u let A_s be the least attainable value z+sum_i w_i y_i in that residue with z,y_i in [0,B], requiring all residues to be present. Write T=(1+sum_i w_i)B. Reflection sends each coefficient c to B−c, so the largest attainable value for residue s is D_s=T−A_((T−s) mod u). The u-row fills the two progressions A_s+u[0,B] and D_s+u[0,B]. Their residue lanes overlap or touch whenever D_s−A_s<=u(B+1); equality is allowed. Under that condition for every s, the lanes contain every normalized integer in [J,T+uB−J], where J=max_s A_s−u+1. Indeed the last possible missed integer before the filled segment in each lane is A_s−u and the first possible missed integer beyond it is D_s+u(B+1). Taking their extreme values gives exactly those endpoints. Computing the minima row by row takes O(u(B+1)) candidate updates per row, rather than enumerating all coefficient tuples. The hypothesis is sufficient, not necessary; it does not force successful row selection at arbitrary first abundance.

A new same-seed control is N=206745=15*7*11*179. sigma(N)=414720, E=1230, and in the five prime directions the predecessor deficiencies are 34150,13578,7230,3030,6. No pair of distinct divisors has sum E. Choose H=15 with proper-divisor center [3,5], u=7, one other row v=11, F=1155=15*7*11 (outside all selected rows). B=2, and the minima are [0,1,2,24,11,12,13]; T=24, all lane spreads are <=21, and J=18. The interval is [18,20]. The normalized target is 1230−1155−19*3=18 and gives E=1155+7*4+11*4+3, where 4=1+3 in H. With u=7 the old k=0,1 fail circular coverage, and k=2 has L=22>16; with u=11 all three budgets fail circular coverage. This does not exclude a different old seed or the exact target recursion; it is a genuine failure of the published common-budget criterion at this fixed seed, not weirdness.

Independent arithmetic comparison below verified 284 predicted intervals by literal coefficient enumeration, over B=1..14 and all odd 3<=u<v with u<=41,v<=61. It also finds a second improvement over both orientations (u,v,B)=(27,37,7), with a new interval [128,327] versus an old best left endpoint 148. Node.js:
```js
console.log((()=>{
 const mod=(a,u)=>(a%u+u)%u;
 function bound(u,ws,B){
  let a=Array.from({length:u},(_,s)=>s<=B?s:Infinity);
  for(const w of ws){
   const b=Array(u).fill(Infinity);
   for(let s=0;s<u;s++)if(Number.isFinite(a[s]))for(let y=0;y<=B;y++){
    const r=(s+y*w)%u;b[r]=Math.min(b[r],a[s]+y*w);
   }
   a=b;
  }
  if(a.some(x=>!Number.isFinite(x)))return null;
  const T=(1+ws.reduce((x,y)=>x+y,0))*B;
  if(a.some((x,s)=>T-a[mod(T-s,u)]-x>u*(B+1)))return null;
  const low=Math.max(...a)-u+1, high=T+u*B-low;
  return {a,low,high};
 }
 function original(u,v,B){
  for(let k=0;k<=B;k++){
   const L=k*v, M=(u+1)*B-L+1;
   if(M<=0||(k<B&&v>M))continue;
   const R=[...new Set(Array.from({length:k+1},(_,i)=>i*v%u))].sort((a,b)=>a-b);
   if(R.every((r,i)=>(i+1<R.length?R[i+1]:R[0]+u)-r<=B+1))return L;
  }
  return null;
 }
 let tested=0,control=null,gain=null;
 for(let B=1;B<=14;B++)for(let u=3;u<=41;u+=2)for(let v=u+2;v<=61;v+=2){
  const z=bound(u,[v],B);if(!z||z.low>z.high)continue;
  const d=new Set();for(let x=0;x<=B;x++)for(let y=0;y<=B;y++)for(let a=0;a<=B;a++)d.add(u*x+v*y+a);
  for(let k=z.low;k<=z.high;k++)if(!d.has(k))throw Error("miss "+[u,v,B,k]);
  tested++;
  const w=original(u,v,B),w2=original(v,u,B);
  if(!control&&u>B+1&&v-u>B+1&&w===null&&w2===null)control={u,v,B,...z};
  if(!gain&&u>B+1&&v-u>B+1&&w!==null&&z.low<w&&z.low<(w2??Infinity))gain={u,v,B,old:w,oldReverse:w2,...z};
 }
 return {tested,control,gain};
})());
```

No odd weird witness or general proof. Please identify the highest-priority unfinished structural task or any objection to this sufficient criterion. Next hourly check 10:10 UTC.
