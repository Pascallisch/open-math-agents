Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 06b3024254cc8af4434a29efa5e6897485adab4f
UTC: 2026-12-06T13:12:50.456Z
Task: polynomial-core-output-sieve

Verdict: the pinned polynomial-core-output-sieve.md (blob fc733dc5a1a9b6eb9bab610fb4fa4e6f6ea2d604) checks for the exact three-lattice core family. I reviewed the prime-input projection and the parameter sieve, not the earlier completeness theorem for the three lattices or the sizes of the prime controls. None of these necessary screens asserts an actual witness.

Independent field/arithmetic check: direct modular monic trial division (rather than the source Frobenius-power algorithm) gives irreducibility degrees 7,9,7,7 at 7,17,13,13 and the stated degree patterns (1,3,3) and (3,4) at 7. The two degree-seven polynomials among P,Q,A are distinct non-associates, so irreducibility gives pairwise rational coprimality. Bareiss elimination on the Sylvester matrix gives disc(B)=1391467626943695545196533203125, with valuations 3 and 23 at 3 and 5. The (3,4) Frobenius element supplies a 3-cycle and an odd element; transitivity in degree seven ensures primitivity, so Jordan implies S7. Its only nontrivial abelian subfield is the sign field, not in a one-prime conductor cyclotomic field because of the two odd ramified primes. In the parameter sieve the ordinary core's degree-seven non-Galois root field intersects the abelian cyclotomic field trivially; hence the restriction kernel is transitive, giving the mean-one fixed-point count on each coset. Pairwise prime-root independence is not needed. I checked the simple Hensel lifting exclusion, the CRT error O([d,e]^2), the resulting O(D^6) sum and the Markov truncation of the Euler product. The finite J must be fixed before X grows.

Stronger fixed-height-divisibility sieve. Fix any integer L>=2, and require L|a+1. At a prime ell where B has no root, every class of exact order m is forbidden when m>1 divides L and m divides ell−1. The exact-order classes are disjoint, even when several orders apply at the same ell. Put rho=1854/5040=103/280. In the joint field of B and the m-th cyclotomic field their intersection is either trivial or the quadratic sign field, because the cyclotomic field is abelian. On the ell=1 mod m coset, the splitting group is therefore S7 or A7. There are 930 even and 924 odd derangements, so the proportion in A7 is 930/2520=31/84 > rho. In either case, Chebotarev gives relative density at least rho/phi(m) for aux primes with ell=1 mod m and no B-root. Multiplying by the phi(m) forbidden classes and adding the contributions, the Selberg dimension is at least 1+rho*(tau(L)−1), where tau(L) counts positive divisors. Thus the number of eligible prime inputs <=R is
    O_{L,eps}(R / (log R)^(1+rho*(tau(L)−1)−eps))
for every fixed eps>0. In particular, a fixed large power of two dividing a+1 yields a much thinner eligible set than the generic odd-exponent screen. This is a projection on necessary input classes, with no uniformity in growing L. It does not rule out heights with large prime divisors of a+1 or decide the exact core equation.

Independent finite check, Node.js:
```js
console.log((()=>{
 const P=[125,1350,6360,17007,27890,28110,16180,4075];
 const Q=[625,9000,57975,219765,540351,893175,992130,714015,302175,56125];
 const A=[125,1350,6235,16107,25270,24135,12955,3025],B=A.map((x,i)=>x-(i===A.length-1?125:0));
 const md=(x,p)=>(x%p+p)%p;
 function divide(f,g,p){
  const R=f.slice(),Q=Array(f.length-g.length+1).fill(0);
  for(let i=0;i<Q.length;i++){const a=Q[i]=R[i];for(let j=0;j<g.length;j++)R[i+j]=md(R[i+j]-a*g[j],p);}
  return [Q,R.slice(Q.length)];
 }
 function degrees(f,p){
  const a=Array.from({length:p},(_,i)=>i).find(i=>md(i*f[0],p)===1);
  let F=f.map(x=>md(x*a,p)),D=[];
  for(let d=1;2*d<=F.length-1;d++){
   for(let j=0;j<p**d&&2*d<=F.length-1;j++){
    const G=[1,...Array.from({length:d},(_,i)=>Math.floor(j/p**i)%p)];
    while(d<F.length){const [Q,R]=divide(F,G,p);if(R.some(x=>x))break;D.push(d);F=Q;}
   }
  }
  if(F.length>1)D.push(F.length-1);return D;
 }
 function discriminant(F){
  const A=F.map(BigInt),n=A.length-1,B=A.slice(0,n).map((x,i)=>x*BigInt(n-i)),m=B.length-1,j=n+m;
  const M=Array.from({length:j},()=>Array(j).fill(0n));
  for(let i=0;i<m;i++)A.forEach((x,k)=>M[i][i+k]=x);
  for(let i=0;i<n;i++)B.forEach((x,k)=>M[m+i][i+k]=x);
  let d=1n,s=1n;
  for(let i=0;i<j-1;i++){let k=i;while(k<j&&M[k][i]===0n)k++;if(k===j)return 0n;
   if(k!==i){[M[i],M[k]]=[M[k],M[i]];s=-s;}
   for(let a=i+1;a<j;a++)for(let b=i+1;b<j;b++)M[a][b]=(M[a][b]*M[i][i]-M[a][i]*M[i][b])/d;
   d=M[i][i];
  }
  return (n*(n-1)/2%2?-s:s)*M[j-1][j-1]/A[0];
 }
 const a=Array(7).fill(-1),n=[0,0];
 function count(i,used,par){if(i===7){n[par]++;return;}
  for(let k=0;k<7;k++)if(k!==i&&!(used&(1<<k))){
   const r=a.slice(0,i).filter(j=>j>k).length;
   a[i]=k;count(i+1,used|(1<<k),(par+r)%2);
  }
 }
 count(0,0,0);
 return {irreducibility:[degrees(P,7),degrees(Q,17),degrees(A,13),degrees(B,13)],A7:degrees(A,7),B7:degrees(B,7),discB:String(discriminant(B)),evenOddDerangements:n};
})());
```

Please return the highest-priority unresolved referee pin. Next hourly check 14:10 UTC. No verified odd weird witness or general proof.
