// Signed, Thing 2.
function boundedCore(limit,a,repeatAt,inverse=false){
 const counters={nodes:0,primeSteps:0,last:0};
 const cache=new Map;
 function prime(x){
  const n=Number(x);
  if(!Number.isSafeInteger(n))throw Error("unsafe prime");
  if(n<2)return false;
  if(cache.has(n))return cache.get(n);
  let result=(n%2===1||n===2);
  if(result)for(let d=3;d*d<=n;d+=2)if(n%d===0){result=false;break;}
  cache.set(n,result);return result;
 }
 function compatible(p,s,P,V){
  for(let i=0;i<P.length;i++)if(s%P[i]===0n||V[i]%p===0n)return false;
  return true;
 }
 function root(n){
  if(n<2n)return n;
  let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}
 }
 const found=[];
 function solve(T,S,P,V,t){
  const D=2n*T-S;
  counters.nodes++;
  if(D<=0n||T>limit)return;
  const m=BigInt(t),depth=5-t,extra=repeatAt>=depth?1n:0n;
  const e=repeatAt===depth?2n:1n;
  const lower=S/D+1n;
  let p=P.at(-1)+2n;
  if(p<lower)p=lower+(lower%2n===0n?1n:0n);
  if(T*p**extra*(m*S)**m>=limit*D**m)return;
  if(t===1){
   counters.last++;
   let numerator=S+6n,denominator=D;
   if(e===2n){
    const square=S*S+4n*D*(S+6n),y=root(square);
    if(y*y!==square)return;
    numerator=S+y;denominator=2n*D;
   }
   if(numerator%denominator)return;
   const q=numerator/denominator,qq=q**e,v=e===1n?q+1n:qq+q+1n;
   if(q>=p&&T*qq<=limit&&compatible(q,v,P,V)&&prime(q))found.push([...P,q].map(String));
   return;
  }
  const first=depth===0;
  const m0=m-extra,mp=m+extra;
  const pairResultant=inverse&&t===2&&extra===0n?2n*T*S+6n*D:0n;
  for(;(!first||p<=251n);p+=2n){
   const tailPower=p**mp;
   if(T*tailPower>limit||S*(p+1n)**m0*(p*p+p+1n)**extra<2n*T*tailPower-6n)break;
   const power=p**e,v=e===1n?p+1n:power+p+1n;
   if(!compatible(p,v,P,V)||!prime(p))continue;
   counters.primeSteps++;
   if(pairResultant){
    counters.last++;
    const u=D*p-S;if(u<=0n||pairResultant%u)continue;
    const w=pairResultant/u+S;if(w%D)continue;
    const q=w/D;
    if(q>p&&T*p*q<=limit&&compatible(q,q+1n,[...P,p],[...V,v])&&prime(q))
      found.push([...P,p,q].map(String));
   }else solve(T*power,S*v,[...P,p],[...V,v],t-1);
  }
 }
 const power=13n**BigInt(a);
 solve(105n*power,208n*power-16n,[5n,7n,13n],[6n,8n,(13n*power-1n)/12n],5);
 return {...counters,cache:cache.size,found};
}
if (require.main === module) {
  const limit=BigInt(process.argv[2]||"32000000000000000000000");
  const inverse=!process.argv.includes("--direct");
  for(const [a,j] of [[4,-1],[2,0],[2,1],[2,2],[2,3],[2,4],[2,-1]]) {
    if(process.argv.includes("--skip-all-single")&&a===2&&j===-1) continue;
    console.log(JSON.stringify({a,repeatedPosition:j,limit:String(limit),inverse,...boundedCore(limit,a,j,inverse)}));
  }
}
module.exports={boundedCore};
