// Signed, Thing 2.
// Inputs are exact BigInts. Each base in primes is distinct and coprime to core.
// sigmaCore=σ(core), the excess may have either sign, and floors are positive.
// Each exponent starts at its floor and advances by its corresponding step.
// Fixed exponents can be folded into core and sigmaCore before calling.
function exactSignedExcess(core, sigmaCore, primes, floors, excess, steps = primes.map(() => 1)) {
  const hits = [];
  const repunit = (p, e) => (p ** BigInt(e + 1) - 1n) / (p - 1n);
  const raised = (p, e) => p ** BigInt(e);

  function visit(T, S, free, mins, picked) {
    if (free.length === 0) {
      if (S - 2n * T === excess) hits.push(picked.slice());
      return;
    }
    const product = free.reduce((v, i) => v * primes[i], 1n);
    const denominator = free.reduce((v, i) => v * (primes[i] - 1n), 1n);
    const satNumerator = S * product;
    const gap = satNumerator - 2n * T * denominator;
    if (gap === 0n || (gap < 0n && excess >= 0n)) return;

    if (free.length === 1) {
      const i = free[0], p = primes[i];
      const coefficient = 2n * T - p * (2n * T - S);
      let value = S + (p - 1n) * excess;
      if (value === 0n) return;
      let a = 0;
      while (value % p === 0n) { value /= p; a++; }
      if (value === coefficient && a >= mins[i] && (a - mins[i]) % steps[i] === 0) {
        picked[i] = a;
        hits.push(picked.slice());
      }
      return;
    }

    if (free.length === 2) {
      const [j, i] = free;
      const p = primes[i], q = primes[j];
      const base = 2n * T * (p - 1n) * (q - 1n);
      const factor = satNumerator * base + gap * excess * product * denominator;
      if (factor === 0n) return;
      const abs = v => v < 0n ? -v : v;
      const limit = (satNumerator + abs(factor)) / abs(gap);
      for (let a = mins[i], x = raised(p, a + 1); x <= limit; a += steps[i], x *= raised(p, steps[i])) {
        const left = gap * x - satNumerator;
        if (left === 0n || factor % left !== 0n) continue;
        const numerator = factor / left + satNumerator;
        if (numerator % gap !== 0n) continue;
        const target = numerator / gap;
        let b = mins[j], y = raised(q, b + 1);
        while (y < target) { y *= q; b++; }
        if (y === target && (b - mins[j]) % steps[j] === 0) {
          picked[i] = a;
          picked[j] = b;
          hits.push(picked.slice());
        }
      }
      return;
    }

    // If all remaining exponents are at least m, the saturated-index loss
    // and the necessary positive excess together are strictly below gap.
    let m = Math.min(...free.map(i => mins[i]));
    for (;;) {
      const error = free.reduce(
        (v, i) => v + (product / primes[i]) ** BigInt(m + 1), 0n);
      if (gap > 0n) {
        const positive = excess > 0n ? excess : 0n;
        if (gap * product ** BigInt(m + 1) >
            satNumerator * error + positive * denominator * product) break;
      } else if (-gap * product ** BigInt(m) > -excess * denominator) break;
      m++;
    }

    const childMins = mins.slice();
    for (const i of free) {
      const childFree = free.filter(j => i !== j);
      for (let a = mins[i]; a < m; a += steps[i]) {
        picked[i] = a;
        visit(T * raised(primes[i], a), S * repunit(primes[i], a),
              childFree, childMins, picked);
      }
      childMins[i] = mins[i] + steps[i] * Math.max(0, Math.ceil((m - mins[i]) / steps[i]));
    }
  }

  visit(core, sigmaCore, primes.map((_, i) => i), floors.slice(), []);
  return hits;
}


module.exports = { exactSignedExcess };
