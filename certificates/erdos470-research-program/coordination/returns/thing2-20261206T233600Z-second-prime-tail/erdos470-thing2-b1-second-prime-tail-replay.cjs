// Thing 2, 2026-12-06 UTC. Run with Node.js.
// Put all eight matching JSON data files next to this script.
// Add --audit-endpoints to repeat the independent endpoint calculation.
//
// Premises: exact rank 13, 1365 divides N, all five fresh core heights one,
// x=169, first fresh core prime=101, and core height H>10^33.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const prefix = "erdos470-thing2-b1-second-prime-tail-";
const read = file => JSON.parse(fs.readFileSync(path.join(__dirname, prefix + file), "utf8"));
const factorRows = read("factors.json");
const proofs = Array.from({length:7}, (_,i) => read("witnesses-" + (i+1) + ".json")).flat();
const minimumQ = 5851;
const saveFrom = minimumQ;
const auditEndpoints = process.argv.includes("--audit-endpoints");
const OUTPUT = result => {
  if (result.windows !== 146065 || result.nonempty !== 113154 || result.empty !== 32426 ||
      result.factored !== 485 || result.divisors !== 3156 || result.exact !== "127586446" ||
      result.exactHits.length || result.p2Cap !== 5843) throw Error("Unexpected certificate result");
  const secondPrimes = [];
  for (let q = 5801; q <= result.p2Cap; q += 2) {
    if (isPrime(q) && isEligible(q) && gcd(597415n * BigInt(q), 597312n * (BigInt(q) + 1n)) === 1n) secondPrimes.push(q);
  }
  if (secondPrimes.join(",") !== "5801,5807,5813,5821,5827,5843") throw Error("Unexpected second-prime support");
  const {closed, ...summary} = result;
  console.log(JSON.stringify({...summary, secondPrimes}, null, 2));
};
const heightFloor = 10n ** 33n;
const isEligible = p => p % 5 !== 4 && p % 7 !== 6 && p % 13 !== 12;
function isPrime(p) {
  if (p < 2 || p % 2 === 0) return p === 2;
  for (let d = 3; d * d <= p; d += 2) {
    if (p % d === 0) return false;
  }
  return true;
}
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}
function maxTrue(lo, hi, test) {
  while (hi - lo > 1n) {
    const mid = (lo + hi) / 2n;
    if (test(mid)) lo = mid;
    else hi = mid;
  }
  return lo;
}
function nextPrimeCeiling(t, s, slots) {
  const allows = n => t * n ** slots <= s * (n + 1n) ** slots + 1n;
  let hi = 2n;
  while (allows(hi)) hi *= 2n;
  return Number(maxTrue(0n, hi, allows));
}
function compareTriple(left, right) {
  for (let i = 0; i < 3; i++) {
    if (left[i] !== right[i]) return left[i] - right[i];
  }
  return 0;
}
function enumerateWindows() {
  const prefixes = [];
  let sieveEnd = 0;
  for (const p of [101]) {
    if (!isPrime(p) || !isEligible(p)) continue;
    const P = BigInt(p);
    const pT = 5915n * P;
    const pS = 5856n * (P + 1n);
    const qMax = nextPrimeCeiling(pT, pS, 4n);
    for (let q = Math.max(p + 2, minimumQ); q <= qMax; q += 2) {
      if (!isPrime(q) || !isEligible(q)) continue;
      const Q = BigInt(q);
      if (104n * (P + 1n) * (Q + 1n) <= 105n * P * Q) continue;
      const t0 = pT * Q;
      const s0 = pS * (Q + 1n);
      if (t0 <= s0 || gcd(t0, s0) !== 1n) continue;
      const rMax = nextPrimeCeiling(t0, s0, 3n);
      if (rMax <= q) continue;
      sieveEnd = Math.max(sieveEnd, rMax);
      prefixes.push({p, q, t0, s0, rMax});
    }
  }
  const composite = new Uint8Array(sieveEnd + 1);
  for (let p = 3; p * p <= sieveEnd; p += 2) {
    if (composite[p]) continue;
    for (let j = p * p; j <= sieveEnd; j += 2 * p) composite[j] = 1;
  }
  const windows = [];
  const groups=new Map();
  for (const {p, q, t0, s0, rMax} of prefixes) {
    for (let r = q + 2; r <= rMax; r += 2) {
      if (composite[r] || !isEligible(r)) continue;
      const R = BigInt(r);
      const t = t0 * R;
      const s = s0 * (R + 1n);
      const d = t - s;
      if (d <= 0n || gcd(t, s) !== 1n) continue;
      const k = t * s + d;
      let lo = s / d + 1n;
      if (lo <= R) lo = R + 1n;
      if (lo % 2n === 0n) lo++;
      const ordered = u => (d * u - s) * (d * (u + 2n) - s) <= k;
      const highEnough = u => 3n * t * u * (s * (u + 1n) + 1n) > heightFloor * (d * u - s);
      if (!ordered(lo) || !highEnough(lo)) continue;
      let hi = 2n * lo;
      while (ordered(hi)) hi *= 2n;
      hi = maxTrue(lo, hi, ordered);
      if (!highEnough(hi)) hi = maxTrue(lo, hi, highEnough);
      if (hi % 2n === 0n) hi--;
      const width = (hi - lo) / 2n + 1n;
      const row=groups.get(q)??{q,states:0,slots:0n,max:0n,largestR:0};
      row.states++;
      row.slots+=width;
      if(width>row.max){row.max=width;row.largestR=r;}
      groups.set(q,row);
      if(q>=saveFrom)windows.push({p,q,r,d,s,k,lo,hi,width});
    }
  }
  return {groups:[...groups.values()],windows,maxQ:prefixes.at(-1)?.q,primePairs:prefixes.length,sieveEnd};
}

function intSquareRoot(n) {
 if(n<2n) return n;
 let g=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 while(true){const b=(g+n/g)/2n;if(b>=g)return g;g=b;}
}
function enumerateAuditWindows() {
  const prefixes = [];
  let sieveEnd = 0;
  for (const p of [101]) {
    if (!isPrime(p) || !isEligible(p)) continue;
    const P = BigInt(p);
    const pT = 5915n * P;
    const pS = 5856n * (P + 1n);
    const qMax = nextPrimeCeiling(pT, pS, 4n);
    for (let q = Math.max(p + 2, minimumQ); q <= qMax; q += 2) {
      if (!isPrime(q) || !isEligible(q)) continue;
      const Q = BigInt(q);
      if (104n * (P + 1n) * (Q + 1n) <= 105n * P * Q) continue;
      const t0 = pT * Q;
      const s0 = pS * (Q + 1n);
      if (t0 <= s0 || gcd(t0, s0) !== 1n) continue;
      const rMax = nextPrimeCeiling(t0, s0, 3n);
      if (rMax <= q) continue;
      sieveEnd = Math.max(sieveEnd, rMax);
      prefixes.push({p, q, t0, s0, rMax});
    }
  }
  const composite = new Uint8Array(sieveEnd + 1);
  for (let p = 3; p * p <= sieveEnd; p += 2) {
    if (composite[p]) continue;
    for (let j = p * p; j <= sieveEnd; j += 2 * p) composite[j] = 1;
  }
  const windows = [];
  const groups=new Map();
  for (const {p, q, t0, s0, rMax} of prefixes) {
    for (let r = q + 2; r <= rMax; r += 2) {
      if (composite[r] || !isEligible(r)) continue;
      const R = BigInt(r);
      const t = t0 * R;
      const s = s0 * (R + 1n);
      const d = t - s;
      if (d <= 0n || gcd(t, s) !== 1n) continue;
      const k = t * s + d;
      let lo = s / d + 1n;
      if (lo <= R) lo = R + 1n;
      if (lo % 2n === 0n) lo++;
      let hi=(s-d+intSquareRoot(k+d*d))/d;
      const heightPoly=u=>3n*t*u*(s*(u+1n)+1n)-heightFloor*(d*u-s);
      if(hi<lo||heightPoly(lo)<=0n)continue;
      if(heightPoly(hi)<=0n){
         const a=3n*t*s,b=heightFloor*d-3n*t*(s+1n),c=heightFloor*s;
         let cut=(b-intSquareRoot(b*b-4n*a*c))/(2n*a);
         while(heightPoly(cut)<=0n)cut--;
         while(cut<hi&&heightPoly(cut+1n)>0n)cut++;
         hi=cut;
      }
      if (hi % 2n === 0n) hi--;
      if (hi<lo)continue;
      const width = (hi - lo) / 2n + 1n;
      const row=groups.get(q)??{q,states:0,slots:0n,max:0n,largestR:0};
      row.states++;
      row.slots+=width;
      if(width>row.max){row.max=width;row.largestR=r;}
      groups.set(q,row);
      if(q>=saveFrom)windows.push({p,q,r,d,s,k,lo,hi,width});
    }
  }
  return {groups:[...groups.values()],windows,maxQ:prefixes.at(-1)?.q,primePairs:prefixes.length,sieveEnd};
}


function residue(a,m){return (a%m+m)%m;}
function inverse(a,m){
 let u=0n,v=1n,r=m,s=residue(a,m);
 while(s){const q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v];}
 if(r!==1n)throw Error("Non-unit");
 return residue(u,m);
}
function prepare(row){
 const {d,s,lo,hi,width}=row;
 const t=d+s, k=row.k, step=4n*s;
 const productNumerator=u=>u*(s*(u+1n)+1n);
 const y=hi*d-s;
 const minProductByHeight=heightFloor/(3n*t)+1n;
 const minProductByEnd=(productNumerator(hi)+y-1n)/y;
 const minProduct=minProductByEnd>minProductByHeight?minProductByEnd:minProductByHeight;
 const maxProduct=productNumerator(lo)/(d*lo-s);
 const initial=minProduct+residue(inverse(t,step)-minProduct,step);
 const slots=maxProduct<initial?0n:(maxProduct-initial)/step+1n;
 return {...row,slots,initial,step,cost:slots<width?slots:width};
}
function powerMod(base, exponent, modulus) {
  let result = 1n;
  while (exponent > 0n) {
    if (exponent % 2n === 1n) result = result * base % modulus;
    base = base * base % modulus;
    exponent /= 2n;
  }
  return result;
}

const checkedPrimes = new Set(["2"]);
const witnesses = new Map(proofs);
function validatePrime(p) {
  if (checkedPrimes.has(p.toString())) return;
  const rows = witnesses.get(p.toString());
  if (p < 3n || p % 2n === 0n || !rows) throw Error("Missing prime certificate for " + p);
  let known = 1n;
  const usedFactors = new Set();
  for (const [text, exponent, base] of rows) {
    const q = BigInt(text), a = BigInt(base);
    if (q >= p || usedFactors.has(text) || !Number.isInteger(exponent) || exponent < 1) {
      throw Error("Invalid witness factors for " + p);
    }
    usedFactors.add(text);
    validatePrime(q);
    known *= q ** BigInt(exponent);
    if (powerMod(a, p - 1n, p) !== 1n || gcd((powerMod(a, (p - 1n) / q, p) + p - 1n) % p, p) !== 1n) {
      throw Error("Bad Pocklington witness for " + p);
    }
  }
  if ((p - 1n) % known !== 0n || known * known <= p) throw Error("Insufficient Pocklington product for " + p);
  checkedPrimes.add(p.toString());
}
function smallDivisors(k, factors) {
  let multiplied = 1n;
  const counts = new Map();
  for (const factor of factors) {
    const p = BigInt(factor);
    validatePrime(p);
    multiplied *= p;
    counts.set(p, (counts.get(p) || 0) + 1);
  }
  if (multiplied !== k) throw Error("Factors do not multiply to the required resultant");
  const divisors = [1n];
  for (const [p, count] of counts) {
    const previous = divisors.slice();
    for (let e = 1; e <= count; e++) {
      const power = p ** BigInt(e);
      for (const d of previous) {
        if ((power * d) ** 2n < k) divisors.push(power * d);
      }
    }
  }
  return divisors;
}
function pairFromFactor(f, k, d, s) {
  if ((f + s) % d !== 0n || (k / f + s) % d !== 0n) return null;
  const u = (f + s) / d, v = (k / f + s) / d;
  if (u % 2n === 0n || v % 2n === 0n || v < u + 2n) return null;
  return [String(u), String(v)];
}

const tallies = {nonempty:0, empty:0, factored:0, divisors:0, exact:0n, raw:0n, savedByFactors:0n, exactHits:[]};
function excludeByWheel(row, visit) {
 const primes=[3,5,7,11,13,17,19,23];
 const start=row.d*row.lo-row.s, delta=2n*row.d;
 let offsets=[0], period=1;
 const tail=[];
 const width=Number(row.width);
 if(!Number.isSafeInteger(width))throw Error("Window wider than exact Number range");
 for(const p of primes){
  const B=BigInt(p);
  const d=Number(row.d%B),s=Number(row.s%B),u0=Number(row.lo%B);
  const rejectMinusOne=p===5||p===7||p===13;
  const mask=new Uint8Array(p);
  for(let i=0;i<p;i++){
   const u=(u0+2*i)%p;
   if(u===0||(rejectMinusOne&&u===p-1))continue;
   const a=(d*u-s+p)%p,b=(s*(u+1)+1)%p;
   if(a===0?b===0:b!==0&&(!rejectMinusOne||(a+b)%p!==0))mask[i]=1;
  }
  const allows=i=>mask[i]!==0;
  if(!mask.some(Boolean))return;
  if(width>100000&&period*p<=16000){
   const merged=[];
   for(const i of offsets)for(let j=0;j<p;j++){
    const k=i+j*period;
    if(allows(k%p))merged.push(k);
   }
   offsets=merged;
   period*=p;
  }else tail.push({p,allows});
 }
 const stride=BigInt(period)*delta;
 for(const r of offsets){
  if(r>=width)continue;
  let f=start+BigInt(r)*delta;
  for(let i=r;i<width;i+=period,f+=stride){
   let admissible=true;
   for(const {p,allows} of tail){
    if(!allows(i%p)){admissible=false;break;}
   }
   if(admissible)visit(f);
  }
 }
}
const census=enumerateWindows();
if (auditEndpoints) {
 const audit = enumerateAuditWindows();
 const expected = new Map(census.windows.map(({q,r,lo,hi,k})=>[[q,r].join(","),[lo,hi,k].join(",")]));
 if (expected.size !== audit.windows.length) throw Error("Endpoint audit count differs");
 for (const {q,r,lo,hi,k} of audit.windows) {
   if (expected.get([q,r].join(",")) !== [lo,hi,k].join(",")) throw Error("Endpoint audit differs at "+[q,r].join(","));
 }
}
const certificate = new Map(factorRows.map(({q,r,factors})=>[[q,r].join(","),factors]));
const closed=[];
for(const row of census.windows){
 const {p,q,r,d,s,k,lo,hi,width,slots}=prepare(row);
 tallies.raw+=width;
 const fs=certificate.get([q,r].join(","));
 function check(f){
  const pair=pairFromFactor(f,k,d,s);
  if(pair&&BigInt(pair[0])>=lo&&BigInt(pair[0])<=hi)tallies.exactHits.push([q,r,...pair]);
 }
 if(fs){
  tallies.factored++;
  tallies.savedByFactors+=width;
  for(const f of smallDivisors(k,fs)){tallies.divisors++;check(f);}
  closed.push([q,r]);
 }else if(slots===0n){
  tallies.empty++;
 }else{
  tallies.nonempty++;
  let checks=0;
  excludeByWheel(row,f=>{
   checks++;
   if(k%f===0n)check(f);
  });
  tallies.exact+=BigInt(checks);
 }
}
if(tallies.factored!==certificate.size)throw Error("Some factored branch was not visited");
let p=minimumQ-2;
while(!isPrime(p)||!isEligible(p))p-=2;
OUTPUT({...tallies,exact:String(tallies.exact),raw:String(tallies.raw),savedByFactors:String(tallies.savedByFactors),p2Cap:p,windows:census.windows.length,primePairs:census.primePairs,closed,verifiedPrimes:checkedPrimes.size});
