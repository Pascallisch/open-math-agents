// Necessary residue checks for a terminal pair of distinct prime powers.
// The exact solver still checks order, primality, compatibility, and deficiency.
const moduli = [3, 5, 7, 11, 13, 17, 19, 9, 128];
const tables = new Map();

function blockResidues(base, exponent, modulus) {
  let power = 1;
  let sigma = 1;
  for (let i = 0; i < exponent; i++) {
    power = power * base % modulus;
    sigma = (sigma + power) % modulus;
  }
  return [power, sigma];
}

function pairTable(modulus, a, b, basePrime, requireUnitSigma) {
  const key = [modulus, a, b, requireUnitSigma].join(":");
  if (tables.has(key)) return tables.get(key);
  const table = new Uint8Array(modulus * modulus);
  for (let p = 1; p < modulus; p++) {
    if (p % basePrime === 0) continue;
    const [leftPower, leftSigma] = blockResidues(p, a, modulus);
    for (let q = 1; q < modulus; q++) {
      if (q % basePrime === 0) continue;
      const [rightPower, rightSigma] = blockResidues(q, b, modulus);
      const product = leftPower * rightPower % modulus;
      const sigma = leftSigma * rightSigma % modulus;
      if (!requireUnitSigma || sigma !== 0) table[product * modulus + sigma] = 1;
    }
  }
  tables.set(key, table);
  return table;
}

// Inputs describe an ascending positive product progression with s | (tR - 1).
// T = 3t, S = 6s, and the target core has gcd(H, sigma(H)) = 3.
function makePairResidueMasks(first, stride, t, s, a, b, minBase) {
  const firstNumerator = t * first - 1n;
  const stepNumerator = t * stride;
  if (firstNumerator % s !== 0n || stepNumerator % s !== 0n) {
    throw new Error("Expected a progression satisfying the terminal product congruence");
  }
  const firstSigma = firstNumerator / s;
  const stepSigma = stepNumerator / s;
  const masks = [];
  for (const modulus of moduli) {
    const basePrime = modulus === 9 ? 3 : modulus === 128 ? 2 : modulus;
    if (BigInt(basePrime) >= minBase) continue;
    const m = BigInt(modulus);
    const requireUnitSigma = modulus !== 3 && modulus !== 9 && modulus !== 128 && t % m === 0n;
    const table = pairTable(modulus, a, b, basePrime, requireUnitSigma);
    const startProduct = Number(first % m);
    const startSigma = Number(firstSigma % m);
    const deltaProduct = Number(stride % m);
    const deltaSigma = Number(stepSigma % m);
    const mask = new Uint8Array(modulus);
    for (let i = 0; i < modulus; i++) {
      const product = (startProduct + i * deltaProduct) % modulus;
      const sigma = (startSigma + i * deltaSigma) % modulus;
      mask[i] = table[product * modulus + sigma];
    }
    masks.push(mask);
  }
  return masks;
}

function passesPairResidueMasks(index, masks) {
  for (const mask of masks) {
    if (mask[index % mask.length] === 0) return false;
  }
  return true;
}

module.exports = { makePairResidueMasks, passesPairResidueMasks };


// Finite (at most 32) dispatches use only the surviving zero-based slots.
// Re-use paired residue tables; an empty early mask saves all later setup.
function pairResidueSlots(first,stride,t,s,a,b,minBase,count){
 const sigma=(t*first-1n)/s, dSigma=t*stride/s;
 if(s*sigma!==t*first-1n||s*dSigma!==t*stride)throw Error('nonintegral pair progression');
 let slots=Array.from({length:count},(_,i)=>i);
 for(const m of [9,128,5,7,11,13,17,19]){
  const ell=m===9?3:m===128?2:m;
  if(BigInt(ell)>=minBase)continue;
  const M=BigInt(m), tab=pairTable(m,a,b,ell,m!==9&&m!==128&&t%M===0n);
  const x=Number(first%M),y=Number(sigma%M),dx=Number(stride%M),dy=Number(dSigma%M);
  let n=0;
  for(const i of slots)if(tab[((x+i*dx)%m)*m+(y+i*dy)%m])slots[n++]=i;
  slots.length=n;
  if(!n)break;
 }
 return slots;
}
module.exports.pairResidueSlots=pairResidueSlots;
