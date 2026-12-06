function pow(base, exponent) {
  return base ** BigInt(exponent);
}
function integerRoot(value, exponent) {
  if (exponent === 1 || value <= 1n) return value;
  let low = 1n, high = 1n << BigInt(Math.ceil(value.toString(2).length / exponent));
  while (high - low > 1n) {
    const mid = (low + high) / 2n;
    if (pow(mid, exponent) <= value) low = mid;
    else high = mid;
  }
  return low;
}
function inverse(a, m) {
  let r = m, v = a % m, x = 0n, y = 1n;
  while (v) {
    const q = r / v;
    [r,v] = [v,r-q*v];
    [x,y] = [y,x-q*y];
  }
  return r === 1n ? (x % m + m) % m : null;
}
function twoAdicFloor(exponents) {
  let shift = 0;
  for (const exponent of exponents) {
    for (let e = exponent + 1; e % 2 === 0; e /= 2) shift++;
  }
  return shift;
}
function firstProduct(T, S, low, high, minimum, exponents, maxProducts) {
  const t = T / 3n, s = S / 6n;
  if (T % 3n || S % 6n || s < 2n || t % 2n !== 1n) throw Error("Unexpected prefix");
  let min = exponents.reduce((z,e,i) => z * pow(minimum + 2n * BigInt(i), e), 1n);
  const heightMin = low / T + 1n;
  if (heightMin > min) min = heightMin;
  const max = high / T;
  if (min > max) return { count: 0 };
  const allEven=exponents.every(e => e % 2 === 0);
  // H=T*R≡3 mod 128 follows from the 1365 seed and even 13-height,
  // so (T/3)*R≡1 mod 128.  Merge it into the parity progression.
  if(allEven && s%128n!==0n)return {count:0};
  let modulus=s << BigInt(allEven?1:twoAdicFloor(exponents));
  while(modulus%128n!==0n)modulus<<=1n;
  if ((max - min) / modulus + 1n > BigInt(maxProducts)) return null;
  const invert = inverse(t, modulus);
  if (invert === null) return { count: 0 };
  const residue = (allEven ? invert * (1n + s) : invert) % modulus;
  const first = min + (residue - min % modulus + modulus) % modulus;
  return { first, max, modulus, count: first > max ? 0 : Number((max - first) / modulus + 1n) };
}
function primeTable(limit) {
  const comp = new Uint8Array(limit + 1), primes = [];
  for (let n = 2; n <= limit; n++) {
    if (comp[n]) continue;
    primes.push(BigInt(n));
    if (n * n <= limit) for (let m = n * n; m <= limit; m += n) comp[m] = 1;
  }
  return { limit: BigInt(limit), primes };
}
// Return null when the certified factors are insufficient. An empty array proves rejection.
function factorPattern(product, minimum, exponents, table) {
  let left = product, index = 0;
  const factors = [];
  const tailWeight = exponents.map((_, i) => exponents.slice(i).reduce((a,b) => a+b,0));
  for (const p of table.primes) {
    if (p >= minimum && left < pow(p, tailWeight[index])) return [];
    if (left % p) continue;
    if (p < minimum) return [];
    let valuation = 0;
    do { left /= p; valuation++; } while (left % p === 0n);
    if (valuation !== exponents[index++]) return [];
    factors.push(p);
    if (index === exponents.length) return left === 1n ? factors : [];
  }
  const nextMinimum = minimum > table.limit + 1n ? minimum : table.limit + 1n;
  if (left < pow(nextMinimum, tailWeight[index])) return [];
  if (index + 1 !== exponents.length) return null;
  const base = integerRoot(left, exponents[index]);
  if (base < nextMinimum || pow(base, exponents[index]) !== left) return [];
  if (base >= (table.limit + 1n) ** 2n) return null;
  // A composite base here has a prime factor at most table.limit, already tested.
  return factors.concat(base);
}
function searchProducts(T, S, low, high, minPrime, exponents, table, cap = 16) {
  const window = firstProduct(T, S, low, high, minPrime, exponents, cap);
  if (window === null) return null;
  if (!window.count) return { tested: 0, unresolved: 0, pairs: [] };
  const pairs = [];
  let unresolved = 0;
  for (let z = window.first; z <= window.max; z += window.modulus) {
    const factors = factorPattern(z, minPrime, exponents, table);
    if (factors === null) { unresolved++; continue; }
    if (!factors.length) continue;
    const sigma = factors.reduce((out,p,i) => out * (pow(p,exponents[i]+1)-1n)/(p-1n), 1n);
    if (S * sigma === 2n * T * z - 6n) pairs.push(factors);
  }
  return { tested: window.count, unresolved, pairs };
}
module.exports = { searchProducts, firstProduct, primeTable };

