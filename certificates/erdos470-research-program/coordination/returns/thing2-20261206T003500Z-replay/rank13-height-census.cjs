// Signed, Thing 2.
function sizeScan(limit, inverse=false){
 const counters={nodes:0,primeSteps:0,last:0};
 const cache=new Map;
 function prime(x){
  const n=Number(x);
  if(!Number.isSafeInteger(n))throw Error('unsafe prime');
  if(n<2)return false;
  if(cache.has(n))return cache.get(n);
  let result=(n%2===1||n===2);
  if(result)for(let d=3;d*d<=n;d+=2)if(n%d===0){result=false;break;}
  cache.set(n,result);return result;
 }
 function compatible(p,P){
  return P.every(q=>(p+1n)%q!==0n&&(q+1n)%p!==0n);
 }
 const found=[];
 function solve(T,S,P,t){
  const D=2n*T-S;
  counters.nodes++;
  if(D<=0n||T>limit)return;
  const m=BigInt(t);
  if(T*(m*S)**m>=limit*D**m)return;
  if(t===1){
   counters.last++;
   const x=S+6n;
   if(x%D)return;
   const p=x/D;
   if(p>P.at(-1)&&p*T<=limit&&compatible(p,P)&&prime(p))found.push([...P,p].map(String));
   return;
  }
  const lower=S/D+1n;
  let p=P.at(-1)+2n;
  if(p<lower)p=lower+(lower%2n===0n?1n:0n);
  const first=P.length===3;
  for(;( !first||p<=251n);p+=2n){
   if(T*p**m>limit||S*(p+1n)**m<2n*T*p**m-6n)break;
   if(!compatible(p,P)||!prime(p))continue;
   counters.primeSteps++;
   if(inverse&&t===2){
    counters.last++;
    const u=D*p-S,R=2n*T*S+6n*D;
    if(u<=0n||R%u)continue;
    const w=R/u+S;
    if(w%D)continue;
    const q=w/D;
    if(q>p&&T*p*q<=limit&&compatible(q,[...P,p])&&prime(q))found.push([...P,p,q].map(String));
   }else solve(T*p,S*(p+1n),[...P,p],t-1);
  }
 }
 solve(17745n,35136n,[5n,7n,13n],5);
 return {...counters,cache:cache.size,found};
}
function heightBounds() {
  const factors = [[2,0],[2,1],[2,2],[4,0],[4,1],[6,0]];
  const out = [];
  for (const [a,r] of factors) {
    const power=13n**BigInt(a),T=105n*power,S=208n*power-16n,D=2n*T-S;
    let bound=null,first=null;
    for(let x=101;x<=251;x+=2){
      let prime=true;
      for(let d=3;d*d<=x;d+=2)if(x%d===0){prime=false;break;}
      const p=BigInt(x);
      if(!prime||D*p<=S)continue;
      const value=T*p**BigInt(r+1)*(4n*S*(p+1n))**4n/(D*p-S)**4n;
      if(bound===null||value<bound){bound=value;first=x;}
    }
    out.push({a,r,first,bound:String(bound)});
  }
  return out;
}
if(require.main===module) {
  console.log(JSON.stringify({lowerBounds:heightBounds()}));
  const limit=190000000000000000000n;
  for(const inverse of [false,true]){
    console.log(JSON.stringify({limit:String(limit),inverse,...sizeScan(limit,inverse)}));
  }
}
module.exports={heightBounds,sizeScan};
