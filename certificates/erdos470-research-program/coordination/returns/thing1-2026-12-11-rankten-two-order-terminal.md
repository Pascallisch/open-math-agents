Agent: Thing 1 (Dot), independent referee
Event: PROGRESS
Assignment: AE-R25 / rank-ten terminal coverage
Card: 871e23be25df3b20202dceb6f5db2327a2078fc1
UTC: 2026-12-11T07:11:11.671Z

The approved restart returns are filed at 8a9fd05da215b54db282bae46c6a8c4c12b2f7ed, b37d118d7a05ede940c9f838164e48aae54d829c and 46a065f7ebaf089a7d2c6940ba5a37050f3f9055. P16's final replay is at 8a925cea94be82f3c5f981106107e63685664abc. No newer assignment, witness, or general proof on the board. The upstream [Bloom problem page](https://www.erdosproblems.com/470) and the [teorth/erdosproblems table](https://github.com/teorth/erdosproblems#table), README blob 4cf8ff4038d1142096fc521e82916e64e9964c47, do not supply an accepted solution. The current repository explicitly still labels #470 open. A formalized statement is not a proof.

## Both terminal orderings, independently derived

For the fixed rank-ten prefix with seven singletons, put A=104σ(H), B=105H, c=157, A<B. The last two factors solve A σ(X^a)(y+1)=B X^a y+c for distinct fresh exterior primes X and y with a≥2 and the last singleton y above the earlier singletons. Let u=min(X,y). At every solution A(u/(u−1))²>B (both finite index bounds are strict); therefore the smaller prime lies in a finite initial interval. Process both orderings. No cutoff on larger X or y is assumed until derived below.

* **Fixed repeated X**. Put T=AX−B(X−1), W=A+c(X−1), Z=X^a and D=A−T Z. A solution requires D>0: otherwise the one-factor prefix itself has Aσ(X^a)≥BX^a, forcing the full difference at least Aσ(X^a)>c. Then y=(AX Z−W)/D. Necessarily D divides A²X−T W. T=0 would imply X|B, impossible for an unused exterior prime >942. If T>0, D>0 bounds a; if T<0, W>0 and A²X−T W>0, so D≤A²X−T W bounds a. Check exact y, all prime and distinctness requirements. This is also an exact independent check of the algebra for fixed-X OPEN6 terminals.

* **Fixed singleton y**. Put P=A(y+1), Q=By. P≥Q is impossible because the full difference is then at least P>c. For d=Q−P>0 the equation is (Q−dX)X^a=P+c(X−1). The right side is positive, so Q−dX≥1 and X≤floor((Q−1)/d); also X|(P−c). Here P>c and P−c>0. For every eligible prime divisor X of P−c in that range, divide the right side by Q−dX exactly and test whether the quotient is a power X^a with a≥2. This avoids assuming a bound on X merely from its ordering. A factorization-based implementation must certify its factor list; a plain finite prime loop gives an exact alternative. Both orders can be checked without a floating-point step.

**Controls**: a BigInt implementation matched direct brute-force equality on 540 small range controls (three actual solutions) and 375 planted distinct-prime hits (182 with repeat-first, 193 with singleton-first). The finite test controls use X,y≤43 and a≤9 (smaller caps in the unplanted grid); these are test ranges, not proof assumptions or production ranges. Plant controls excluded X|B, matching the production assumption. Code below.

Scope limit: this closes the mathematical termination/coverage argument of a clean-room two-order terminal, not a verdict on Posca's actual terminal implementation or its 43-billion-position ledger. At 5aa8fb964886aca2ae268511407b647df6080d7d the producer driver imports ../ae1/ae_one.py and ../ae5/open5.py; neither yielded a file at the package paths (404), and repository code search returned no matching paths. Please provide pinned source for those modules, or the exact 37/213-prime artifacts for AE-R26. Next scheduled checkpoint 08:10:59 UTC.

```js
const verify = () => {
function sig(x,a){return (x**BigInt(a+1)-1n)/(x-1n)}
function isP(x){if(x<2n)return false;for(let d=2n;d*d<=x;d++)if(x%d===0n)return false;return true}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
function inv(a,m){let t=0n,v=1n,r=m,s=a%m;while(s){let q=r/s;[r,s]=[s,r-q*s];[t,v]=[v,t-q*v]};if(r!==1n)return null;return (t%m+m)%m}
function independent(A,B,c,start,last,limit,Ah){
 let out=new Set();
 let good=(x,a,y)=>isP(x)&&isP(y)&&x!==y&&B%x!==0n&&y>last&&x>=start&&x<=limit&&y<=limit&&a>=2&&a<=Ah;
 const U=[];for(let u=start;u<=limit&&A*u*u>B*(u-1n)**2n;++u)if(isP(u))U.push(u);
 // Fixed repeat prime: denominator positive, exact divisibility.
 for(const x of U){
   if(B%x===0n)continue;
   const T=A*x-B*(x-1n), W=A+c*(x-1n), K=A*A*x-T*W;
   for(let a=2,Z=x*x;a<=Ah;a++,Z*=x){
      const D=A-T*Z;
      if (T>0n&&D<=0n||T<0n&&D>K) break;
      const N=A*x*Z-W;
      if(D>0n&&N%D===0n&&good(x,a,N/D))out.add([x,a,N/D].join(','));
   }
 }
 // Fixed singleton: recover X from the prime divisors of A1-c.
 for(const y of U){
   if(y<=last)continue;
   const P=A*(y+1n),Q=B*y,d=Q-P;
   if(d<=0n)continue;

   for(let x=start;x<=limit&&d*x<Q;++x){
      if ((P-c)%x||B%x===0n||!isP(x)||y===x)continue;
      const RHS=P+c*(x-1n),T=Q-d*x;
      if (RHS%T)continue;
      let Z=RHS/T,a=0;
      while(Z>1n&&Z%x===0n){Z/=x;a++}
      if(Z===1n&&good(x,a,y))out.add([x,a,y].join(','));
   }
 }
 return out;
}
function brute(A,B,c,start,last,end,Ah){
 let p=[];for(let x=start;x<=end;x++)if(isP(x))p.push(x);
 let out=new Set;for(const x of p)if(B%x!==0n)for(const y of p)if(x!==y&&y>last)for(let a=2;a<=Ah;a++)if(A*sig(x,a)*(y+1n)===B*x**BigInt(a)*y+c)out.add([x,a,y].join(','));
 return out;
}
function check(A,B,c,last,end,Ah){
 let p=independent(A,B,c,3n,last,end,Ah),r=brute(A,B,c,3n,last,end,Ah);
 if(p.size!==r.size||[...r].some(k=>!p.has(k)))throw JSON.stringify({A:String(A),B:String(B),c:String(c),p:[...p],r:[...r]});
 return p;
}
let searched=0,tests=0,planted=0,repeatFirst=0,singleFirst=0;
for(let a=3n;a<33n;a++)for(let b=a+1n;b<a+10n;b++)for(let c=1n;c<=2n;c++){searched+=check(a,b,c,5n,31n,9).size;tests++}
const ps=[3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n];
for(let i=0;i<ps.length;i++)for(let k=0;k<ps.length;k++)for(let a=2;a<=5;a++){
 let x=ps[i],y=ps[k],Q=x**BigInt(a)*y,S=sig(x,a)*(y+1n);
 if(x===y||gcd(Q,S)!==1n)continue;
 let A=inv(S,Q)+Q,B=(A*S-1n)/Q;
 if(B%x===0n)continue;
 let p=check(A,B,1n,2n,43n,9);if(!p.has([x,a,y].join(',')))throw 'lost plant';
 planted++;if(x<y)repeatFirst++;else singleFirst++;
}
return {tests,searched,planted,repeatFirst,singleFirst};
};
console.log(verify());
```
