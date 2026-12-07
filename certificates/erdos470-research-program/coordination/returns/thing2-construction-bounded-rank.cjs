"use strict";

const TARGET_NUM = 105n;
const TARGET_DEN = 104n;
const SHIFT = 157n;
const MIN_PRIME = 107;
const SOLUTIONS = new Set();
const counts = {nodes: 0, primeBranches: 0, heightBranches: 0, oneHeight: 0, smallMultiplier: 0, maxPrimeCap: 0};
let primeLimit = 0;
let primes = [];

function ensurePrimes(limit) {
  if (limit <= primeLimit) return;
  const newLimit = Math.max(limit, 2 * primeLimit, 1024);
  // An oversized search aborts visibly instead of silently dropping branches.
  if (newLimit > 100_000_000) throw Error("prime sieve limit exceeded");
  const composite = new Uint8Array(newLimit + 1);
  for (let p = 2; p * p <= newLimit; p++) {
    if (composite[p]) continue;
    for (let multiple = p * p; multiple <= newLimit; multiple += p) composite[multiple] = 1;
  }
  const nextPrimes = [];
  for (let p = MIN_PRIME; p <= newLimit; p += 2) {
    if (!composite[p]) nextPrimes.push(p);
  }
  primes = nextPrimes;
  primeLimit = newLimit;
}

function inspect(n, divisorSum) {
  if (TARGET_DEN * divisorSum === TARGET_NUM * n + SHIFT) SOLUTIONS.add(String(n));
}

function lastHeight(F, divisorSum, p) {
  counts.oneHeight++;
  const coefficient = TARGET_DEN * divisorSum * p - TARGET_NUM * F * (p - 1n);
  const constant = TARGET_DEN * divisorSum + SHIFT * (p - 1n);
  if (coefficient <= 0n || constant % coefficient !== 0n) return;
  const power = constant / coefficient;
  let remainder = power;
  while (remainder > 1n && remainder % p === 0n) remainder /= p;
  if (power >= p && remainder === 1n) inspect(F * power, divisorSum * (p * power - 1n) / (p - 1n));
}

function search(F, divisorSum, unfixed, unknown, lastPrime) {
  counts.nodes++;
  if (unknown === 0) {
    if (unfixed.length === 0) {
      inspect(F, divisorSum);
      return;
    }
    if (unfixed.length === 1) {
      lastHeight(F, divisorSum, unfixed[0]);
      return;
    }
  }

  let Cnum = divisorSum;
  let Cden = F;
  for (const p of unfixed) {
    Cnum *= p;
    Cden *= p - 1n;
  }
  const difference = TARGET_DEN * Cnum - TARGET_NUM * Cden;
  if (difference === 0n) throw Error("unexpected resonance");

  if (difference < 0n) {
    if (unknown === 0) return;
    const exponent = BigInt(unknown);
    const canReach = (q) => TARGET_DEN * Cnum * q ** exponent > TARGET_NUM * Cden * (q - 1n) ** exponent;
    let left = BigInt(Math.max(MIN_PRIME - 1, lastPrime));
    if (!canReach(left + 1n)) return;
    let right = 2n * left;
    while (canReach(right)) right *= 2n;
    while (right - left > 1n) {
      const mid = (right + left) / 2n;
      if (canReach(mid)) left = mid;
      else right = mid;
    }
    const cap = Number(left);
    counts.maxPrimeCap = Math.max(counts.maxPrimeCap, cap);
    ensurePrimes(cap);
    const candidates = primes;
    let low = 0;
    let high = candidates.length;
    while (low < high) {
      const mid = Math.floor((low + high) / 2);
      if (candidates[mid] <= lastPrime) low = mid + 1;
      else high = mid;
    }
    for (let i = low; i < candidates.length && candidates[i] <= cap; i++) {
      const p = candidates[i];
      counts.primeBranches++;
      search(F, divisorSum, [...unfixed, BigInt(p)], unknown - 1, p);
    }
    return;
  }

  if (unfixed.length === 0) {
    // 104 sigma(F) - 105 F is a positive integer. Any new multiplier m is <= 157.
    if (unknown === 1) {
      ensurePrimes(157);
      for (const p of primes) {
        if (p > 157) break;
        if (p <= lastPrime || BigInt(p) * difference > SHIFT) continue;
        counts.smallMultiplier++;
        inspect(F * BigInt(p), divisorSum * BigInt(p + 1));
      }
    }
    return;
  }

  // If all powers exceed the threshold, the loss from C is too small.
  // N is at least the product of the named powers, so N >= B in that case.
  const B = (TARGET_DEN * Cnum * BigInt(unfixed.length) + SHIFT * Cden) / difference;
  for (const p of unfixed) {
    const others = unfixed.filter((other) => other !== p);
    for (let power = p; power <= B; power *= p) {
      counts.heightBranches++;
      search(F * power, divisorSum * (p * power - 1n) / (p - 1n), others, unknown, lastPrime);
    }
  }
}

// Modulo 104 the equation forces n = 51 mod 104. A prime p <= 103
// would force I(n) >= 104/103, hence n <= 16171.
let smallCandidates = 0;
for (let n = 51; n <= 16171; n += 104) {
  let divisorSum = 0;
  for (let d = 1; d * d <= n; d++) {
    if (n % d !== 0) continue;
    divisorSum += d;
    if (d * d !== n) divisorSum += n / d;
  }
  smallCandidates++;
  inspect(BigInt(n), BigInt(divisorSum));
}
console.log(JSON.stringify({smallCandidates, solutions: [...SOLUTIONS]}));

for (let rank = 1; rank <= 3; rank++) {
  search(1n, 1n, [], rank, 0);
  console.log(JSON.stringify({rank, ...counts, solutions: [...SOLUTIONS]}));
}

