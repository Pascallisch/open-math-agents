"use strict";

const cap = 10n ** 24n;

function mod(value, modulus) {
  const remainder = value % modulus;
  return remainder < 0n ? remainder + modulus : remainder;
}

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function inverse(a, modulus) {
  if (modulus === 1n) return 0n;
  let [oldR, r] = [mod(a, modulus), modulus];
  let [oldS, s] = [1n, 0n];
  while (r !== 0n) {
    const quotient = oldR / r;
    [oldR, r] = [r, oldR - quotient * r];
    [oldS, s] = [s, oldS - quotient * s];
  }
  if (oldR !== 1n) throw new Error("Attempt to invert a nonunit");
  return mod(oldS, modulus);
}

function geometric(p, exponent) {
  let sum = 1n;
  for (let i = 0; i < exponent; i++) sum = p * sum + 1n;
  return sum;
}

// fixedProduct is an exact divisor of V and includes the seed.
// fixedSigma is its divisor sum. The 256 divisor uses the core parity lemma.
function prepare(fixedProduct, fixedSigma, exponent) {
  const sigmaModulus = exponent % 2 === 0
    ? fixedSigma * (256n / gcd(fixedSigma, 256n))
    : fixedSigma;
  if (fixedProduct % 3n || sigmaModulus % 12n) {
    throw new Error("Fixed cofactor must contain the seed");
  }
  const L = sigmaModulus / 12n;
  const J = fixedProduct / 3n;
  const g = gcd(L, J);
  const otherModulus = J / g;
  return {
    fixedProduct, L, J, g, otherModulus,
    joinInverse: inverse(L / g, otherModulus),
    period: L * otherModulus,
  };
}

function leastAllowed(residue, period, p) {
  let u = residue || period;
  if (u % p === 0n) u += period;
  return u;
}

function blockSieve(p, exponent, prepared, limit = cap) {
  const { fixedProduct, L, J, g, otherModulus, joinInverse, period } = prepared;
  const X = p ** BigInt(exponent);
  if (X * fixedProduct > limit || gcd(p, L * J) !== 1n) return [false, null];
  const S = geometric(p, exponent);
  const maximum = (limit / X - 3n * p) / (6n * S);
  const r = mod(-((p - 1n) / 2n) * inverse(X, L), L);
  if (leastAllowed(r, L, p) > maximum) return [false, null];
  if (gcd(S, J) !== 1n) return [true, null];
  const t = mod(-p * inverse(2n * S, J), J);
  if ((t - r) % g !== 0n) return [true, null];
  const offset = mod(((t - r) / g) * joinInverse, otherModulus);
  const u = leastAllowed(r + L * offset, period, p);
  if (u > maximum) return [true, null];

  const V = 3n * p + 6n * u * S;
  const B = 6n * (p - 1n) + 12n * u * X;
  if (V % fixedProduct || B % (12n * L) || X * V > limit ||
      2n * X * V - B * S !== 6n || u % p === 0n) {
    throw new Error("Invalid reconstructed residue");
  }
  return [true, { u, period, maximum, V }];
}

function floorRoot(n, exponent) {
  let low = 0n;
  let high = 1n;
  const power = BigInt(exponent);
  while (high ** power <= n) high *= 2n;
  while (high - low > 1n) {
    const middle = (high + low) / 2n;
    if (middle ** power <= n) low = middle;
    else high = middle;
  }
  return low;
}

function primeTable(bound) {
  const composite = new Uint8Array(bound + 1);
  for (let p = 2; p * p <= bound; p++) {
    if (composite[p]) continue;
    for (let multiple = p * p; multiple <= bound; multiple += p) composite[multiple] = 1;
  }
  return composite;
}

function replay() {
  const [, control] = blockSieve(11n, 1, prepare(105n, 192n, 1), 1155n);
  if (control?.u !== 1n || control.V !== 105n) throw new Error("Positive control failed");
  const composite = primeTable(Number(floorRoot(cap / 6n, 4)));
  const rows = [];
  for (let a = 2; 105n * 13n ** BigInt(a) <= cap; a += 2) {
    const fixedProduct = 105n * 13n ** BigInt(a);
    const fixedSigma = 192n * geometric(13n, a);
    for (let exponent = 2; 6n * 11n ** BigInt(2 * exponent) < cap; exponent++) {
      const prepared = prepare(fixedProduct, fixedSigma, exponent);
      const upper = Number(floorRoot(cap / 6n, 2 * exponent));
      let visited = 0;
      let previous = 0;
      let combined = 0;
      let largest = 0;
      for (let raw = 11; raw <= upper; raw++) {
        if (raw === 13 || composite[raw]) continue;
        const p = BigInt(raw);
        if (fixedProduct * p ** BigInt(exponent) > cap) break;
        const [passesPrevious, hit] = blockSieve(p, exponent, prepared);
        visited++;
        previous += Number(passesPrevious);
        if (hit) {
          combined++;
          largest = raw;
        }
      }
      rows.push({ a, exponent, upper, visited, previous, combined, largest });
    }
  }
  return rows;
}

function directReplay(){
 const targetRows = [[2,2,25000],[2,3,400],[4,2,1800],[4,3,70]];
 const composite = primeTable(Number(floorRoot(cap / 6n,4)));
 return targetRows.map(([a,exponent,minimum])=>{
  const fixedProduct = 105n*13n**BigInt(a);
  const fixedSigma = 192n*geometric(13n,a);
  const prepared = prepare(fixedProduct,fixedSigma,exponent);
  const upper = Number(floorRoot(cap/6n, 2*exponent));
  let progressionVisits = 0, crtLargest=0, directLargest=0, acceptedU=0;
  for(let raw=minimum;raw<=upper;raw++){
   if(composite[raw]) continue;
   const p=BigInt(raw);
   if(prepared.L%p===0n) continue;
   const X=p**BigInt(exponent);
   const S=geometric(p,exponent);
   const [,crt]=blockSieve(p,exponent,prepared);
   if(crt)crtLargest=raw;
   const r=mod(-((p-1n)/2n)*inverse(X,prepared.L),prepared.L);
   for(let u=r||prepared.L; X*(3n*p+6n*u*S)<=cap;u+=prepared.L){
    progressionVisits++;
    if(u%p!==0n&&(3n*p+6n*u*S)%fixedProduct===0n){
     directLargest=raw;
     acceptedU++;
    }
   }
  }
  if(crtLargest!==directLargest)throw new Error("Independent direct progression mismatch");
  return {a,exponent,minimum,progressionVisits,acceptedU,directLargest};
 });
}


function fixedPrefixProbe(){
 const composite=primeTable(Number(floorRoot(cap/6n,4)));
 const rows=[];
 for(const first of [107,131,211,227]){
  for(const exponent of [2,3]){
   const p1=BigInt(first);
   const bare=prepare(105n*13n**2n,192n*geometric(13n,2),exponent);
   const prefix=prepare(bare.fixedProduct*p1,192n*geometric(13n,2)*(p1+1n),exponent);
   let bareCount=0,prefixCount=0,bareMax=0,prefixMax=0;
   const high=Number(floorRoot(cap/6n,2*exponent));
   for(let raw=first+1;raw<=high;raw++){
    if(composite[raw])continue;
    const p=BigInt(raw);
    if (!blockSieve(p, exponent, bare)[1]) continue;
    bareCount++;
    bareMax = raw;
    if (blockSieve(p, exponent, prefix)[1]) {
     prefixCount++;
     prefixMax = raw;
    }
   }
   rows.push({first,exponent,bareCount,prefixCount,bareMax,prefixMax});
  }
 }
 return rows;
}
module.exports={prepare,blockSieve,geometric,replay};
if(require.main===module){
const rows = replay();
console.log(JSON.stringify({
  visited: rows.reduce((sum, row) => sum + row.visited, 0),
  survivingRows: rows.filter(row => row.combined > 0),
  directChecks: directReplay(),
  fixedPrefixChecks: fixedPrefixProbe(),
}, null, 2));

}
