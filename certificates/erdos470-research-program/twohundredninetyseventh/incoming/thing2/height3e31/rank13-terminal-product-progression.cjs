function sqrt(n) {
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  for (;;) {
    const y = (x + n / x) / 2n;
    if (y >= x) return x;
    x = y;
  }
}
function invert(a, modulus) {
  let r = modulus, next = a % modulus, coefficient = 0n, nextCoefficient = 1n;
  while (next) {
    const q = r / next;
    [r, next] = [next, r - q * next];
    [coefficient, nextCoefficient] = [nextCoefficient, coefficient - q * nextCoefficient];
  }
  if (r !== 1n) return null;
  return (coefficient % modulus + modulus) % modulus;
}
// For any set of remaining prime powers, their product lies in this progression.
// The height window is (lowHeight, highHeight], and productFloor is inclusive.
function productProgression(T, S, lowHeight, highHeight, productFloor) {
  const t = T / 3n, s = S / 6n;
  if (T % 3n || S % 6n || s < 2n) throw Error("Unexpected deficiency-six prefix");
  const residue = invert(t, s);
  if (residue === null) return null;
  const heightFloor = lowHeight / T + 1n;
  const min = heightFloor > productFloor ? heightFloor : productFloor;
  const max = highHeight / T;
  const first = min + (residue - min % s + s) % s;
  return first <= max ? { first, max, stride: s } : null;
}
// Retain the caller's primality and support-compatibility checks on all pairs.
function terminalProducts(T, S, lowHeight, highHeight, lowP, highP) {
  const t = T / 3n, s = S / 6n, d = t - s;
  if (d <= 0n) throw Error("Expected deficient prefix");
  const progression = productProgression(T, S, lowHeight, highHeight, lowP * (lowP + 2n));
  if (progression === null) return { tested: 0, pairs: [] };
  const { first, max } = progression;
  let tested = 0;
  const pairs = [];
  for (let z = first; z <= max; z += s) {
    tested++;
    const sum = (d * z - 1n) / s - 1n;
    if (sum <= 2n * lowP) continue;
    const discriminant = sum * sum - 4n * z;
    if (discriminant <= 0n) continue;
    const root = sqrt(discriminant);
    if (root * root !== discriminant || (sum - root) % 2n) continue;
    const p = (sum - root) / 2n, q = sum - p;
    if (p >= lowP && p <= highP && p % 2n && q % 2n) pairs.push([p,q]);
  }
  return { tested, pairs };
}
module.exports = { productProgression, terminalProducts };

