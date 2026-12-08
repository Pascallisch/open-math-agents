// Signed: Thing 2 research draft. Run with Node 18 or later.
// Sorenson–Webster primality bound: https://doi.org/10.1090/mcom/3134.
// Sole integer r in the replay: 1400043223927 = 727 * 1925781601.

const M=200000, L=new Uint8Array(M+1), ps=[];
for(let i=2;i<=M;i++)if(!L[i]){ps.push(i);if(i*i<=M)for(let j=i*i;j<=M;j+=i)L[j]=1}
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
function pow(a,d,n){let t=1n;for(;d;d>>=1n,a=a*a%n)if(d&1n)t=t*a%n;return t}
const bases=[2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n];
function prime(n){
  if(n<=BigInt(M))return n>=2n&&!L[Number(n)];
  if(n>=318665857834031151167461n)throw Error('bound');
  let d=n-1n,k=0;while(!(d&1n)){d>>=1n;k++}
  for(const a of bases){
    if(n%a===0n)return false;
    let t=pow(a,d,n);if(t===1n||t===n-1n)continue;
    let ok=false;for(let i=1;i<k;i++){t=t*t%n;if(t===n-1n){ok=true;break}}
    if(!ok)return false;
  }return true;
}
function rho(n){
  for(const a of bases)if(n%a===0n)return a;
  for(let c=1n;;c++){
    let y=2n,g=1n,r=1,x=0n,ys=0n;const f=(v)=>(v*v+c)%n;
    while(g===1n&&r<=2097152){
      x=y;for(let j=0;j<r;j++)y=f(y);
      for(let k=0;k<r&&g===1n;k+=64){
        ys=y;let d=1n;
        for(let i=0;i<Math.min(64,r-k);i++){y=f(y);d=d*(x-y)%n}
        g=gcd(d<0n?-d:d,n);
      }r*=2;
    }
    if(g===n){do{ys=f(ys);let d=x-ys;g=gcd(d<0n?-d:d,n)}while(g===1n)}
    if(g>1n&&g<n)return g;
  }
}
function factors(n,A){
  if(n===1n)return;
  if(prime(n)){A.push(n);return}
  let d=rho(n);factors(d,A);factors(n/d,A)
}
const legalMax=(p,q)=>384n*(p+1n)*(q+1n)**3n>385n*p*q**3n;
if(legalMax(389n,BigInt(M))||384n*BigInt(M+1)**4n>385n*BigInt(M)**4n)throw Error('coverage');
let pairs=0, factoring=0, scand=0, sps=0, divs=0, valid=0, hits=[], lastp=0, maxN=0n;
for(const pn of ps){
 if(pn<389)continue;
 const p=BigInt(pn);if(384n*(p+1n)**4n<=385n*p**4n)break;lastp=pn;
 for(const qn of ps){
   if(qn<=pn)continue;
   const q=BigInt(qn);if(!legalMax(p,q))break;
   const S=384n*(p+1n)*(q+1n),F=385n*p*q-S;
   if(F<=0n)continue;
   const lower=S/F+1n,lo=lower>q?lower:q+1n,hi=2n*S/F+2n;
   if(hi<lo)continue;
   pairs++;
   function test(s){
     if(!prime(s))return;
     sps++;
     const d=F*s-S,N=S*(s+1n)+1n;
     if(N%d)return;
     const r=N/d;
     if(r<=s)return;
     valid++;console.log({integer:[p,q,s,r].map(String)});
     if(prime(r))hits.push([p,q,s,r].map(String))
   }
   if(hi-lo<=300n){
     scand++;
     for(let s=lo|1n;s<=hi;s+=2n)test(s)
   }else{
     factoring++;
     const C=S*S+F*(S+1n), A=[];
     if(C>maxN)maxN=C;
     factors(C,A);
     if(A.reduce((x,y)=>x*y,1n)!==C)throw Error('factor');
     A.sort((a,b)=>a<b?-1:a>b?1:0);
     const G=[];for(const a of A){if(G.length&&G.at(-1)[0]===a)G.at(-1)[1]++;else G.push([a,1])}
     const LB=F*lo-S,UB=F*hi-S;
     function walk(i,d){
       if(d>UB||d*d>=C)return;
       if(i===G.length){if(d>=LB){divs++;if((d+S)%F===0n)test((d+S)/F)}return}
       const [a,m]=G[i]; for(let e=0;e<=m;e++,d*=a)walk(i+1,d)
     }walk(0,1n)
   }
 }
}
console.log({pairs,factoring,scand,sps,divs,valid,hits,lastp,maxN:String(maxN)});
