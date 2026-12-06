function pow(base, exponent) {
  return base ** BigInt(exponent);
}
function root(n, k) {
  if (k === 1 || n < 2n) return n;
  let lo = 1n, hi = 1n << BigInt(Math.ceil(n.toString(2).length / k));
  while (hi - lo > 1n) {
    const mid = (lo + hi) / 2n;
    if (pow(mid,k) <= n) lo = mid;
    else hi = mid;
  }
  return lo;
}
function evaluate(x, q, a, b) {
  const v = pow(q, b / a);
  let scaled = 1n, xPower = 1n;
  for (let i = 1; i <= a; i++) {
    xPower *= x;
    scaled = scaled * v + xPower;
  }
  const sigmaQ = (pow(q,b+1) - 1n) / (q - 1n);
  return [scaled * sigmaQ, pow(q,b)];
}
function lowerBound(lo, hi, predicate) {
  while (lo < hi) {
    const mid = (lo + hi) / 2n;
    if (predicate(mid)) hi = mid;
    else lo = mid + 1n;
  }
  return lo;
}
// Input bounds restrict both final bases to be at least minBase.
// Returns null for unsupported exponent pairs, so the caller can fall back.
// Returned odd ordered integer pairs still need the existing primality and support tests.
function fixedProductPairs(z, requiredSigma, minBase, a, b) {
  const swapped = a > b;
  const small = Math.min(a,b), large = Math.max(a,b);
  if (large % small !== 0) return null;
  const x = root(z,small), m = large / small;
  if (pow(x,small) !== z) return [];
  const minByOrder = swapped ? minBase : root(x,m+1) + 1n;
  const maxByOrder = swapped ? root(x-1n,m+1) : root(x/minBase,m);
  const lo = minByOrder > minBase ? minByOrder : minBase;
  if (lo > maxByOrder) return [];
  const hi = maxByOrder;
  const compare = q => {
    const [num, den] = evaluate(x,q,small,large);
    return num - requiredSigma * den;
  };
  const valley = lowerBound(lo,hi,q => {
    const [n,d] = evaluate(x,q,small,large);
    const [nextN,nextD] = evaluate(x,q+1n,small,large);
    return n * nextD <= nextN * d;
  });
  if (compare(valley) > 0n) return [];
  const left = lowerBound(lo,valley,q => compare(q) <= 0n);
  const right = valley < hi ? lowerBound(valley+1n,hi,q => compare(q) >= 0n) : left;
  const pairs = [];
  for (const q of left === right ? [left] : [left,right]) {
    if (compare(q) !== 0n || q % 2n === 0n) continue;
    const v = pow(q,m);
    if (x % v !== 0n) continue;
    const p = x / v;
    if (p < minBase || p % 2n === 0n) continue;
    const pair = swapped ? [q,p] : [p,q];
    if (pair[0] < pair[1]) pairs.push(pair);
  }
  return pairs;
}
module.exports = { fixedProductPairs, root };

