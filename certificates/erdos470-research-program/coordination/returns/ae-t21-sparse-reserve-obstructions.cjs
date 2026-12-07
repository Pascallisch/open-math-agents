"use strict";
const assert = require("node:assert/strict");

function divisors(n) {
  return Array.from({length: n}, (_, i) => i + 1).filter((d) => n % d === 0);
}

function subsetSums(coins) {
  const sums = new Set([0]);
  for (const coin of coins) for (const subtotal of [...sums]) sums.add(subtotal + coin);
  return sums;
}

function check({K, x, y, z, E, badReserve, badA, badK, goodReserve, goodCoins, goodDigits}) {
  const N = K * x * y * z;
  const sig = (n) => divisors(n).reduce((a, b) => a + b, 0);
  assert.equal(sig(N) - 2*N, E);
  const primeBases = divisors(N).filter((p) => p > 1 && divisors(p).length === 2);
  for (const p of primeBases) assert.ok(sig(N/p) < 2*N/p);
  const A = subsetSums(divisors(K));
  const sortedA = [...A].sort((a,b)=>a-b);
  const mass = sortedA.at(-1);
  const digits = sortedA.filter((d) => d > 0);
  const affordable = digits.filter((k) => badReserve*k+x+y <= E);
  const checked = [];
  for (const k of affordable) for (const a of digits) {
    const T = E - badReserve*k - x*a;
    const lo = Math.max(1, Math.ceil((T-mass)/y));
    const hi = Math.min(mass, Math.floor(T/y));
    if (lo > hi) continue;
    const rows = Array.from({length: hi-lo+1}, (_,i)=>[lo+i,T-y*(lo+i)]);
    const left = rows.filter(([b])=>A.has(b)).map(([b])=>b);
    const right = rows.filter(([,u])=>A.has(u)).map(([b])=>b);
    assert.ok(left.every((b)=>!right.includes(b)));
    checked.push({a,k,rows,left,right});
  }
  const witness = checked.find(({a,k})=>a===badA&&k===badK);
  assert.ok(witness);
  assert.ok(witness.left.length > 0 && witness.right.length > 0);
  assert.equal(witness.left.length+witness.right.length, witness.rows.length);
  const [a,b,k,u] = goodDigits;
  assert.ok([a,b,k,u].every((digit)=>A.has(digit)));
  assert.equal(x*a+y*b+goodReserve*k+u,E);
  assert.equal(goodCoins.reduce((s,d)=>s+d,0),E);
  assert.equal(new Set(goodCoins).size,goodCoins.length);
  for (const d of goodCoins) assert.ok(d > 0 && d < N && N%d===0);
  console.log(JSON.stringify({N,E,sortedA,badReserve,affordable,checked,witness,goodReserve,goodDigits,goodCoins}));
}

check({K:9,x:5,y:7,z:11,E:558,badReserve:55,badA:9,badK:9,goodReserve:35,goodDigits:[9,12,12,9],goodCoins:[45,21,63,105,315,9]});
check({K:49,x:3,y:11,z:5,E:246,badReserve:55,badA:56,badK:1,goodReserve:15,goodDigits:[49,7,1,7],goodCoins:[147,77,15,7]});

