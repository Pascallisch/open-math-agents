/* Exhaustive search for squarefree weird numbers with exactly k distinct prime
 * factors whose proper prefixes (primes sorted increasingly) are all deficient.
 * Default: odd primes only.  --even allows the prime 2 (validation mode).
 *
 * Notation (as in ../erdos470-coprime-squarefree): S = sigma(m), D = 2m - S,
 * A(m) = set of sums of distinct divisors of m (including 0).  A(m) is
 * symmetric (x in A <=> S - x in A) and A(mp) = A(m) + p*A(m) for p not | m.
 * A(m) is stored as the list of maximal gap intervals inside [0, S/2].
 *
 * For a deficient core m with largest prime P and a final prime q > P with mq
 * abundant (Dq < S), E = S - Dq, and mq is semiperfect iff E in A(mq) =
 * A(m) + q*A(m), i.e. iff E - q*c in A(m) for some c in A(m).  If E in A(m)
 * (c = 0) it is semiperfect, so only E in a gap of A(m) needs work; we
 * enumerate exactly those E, so every final prime q (unbounded) is covered.
 *
 * Build: gcc -O2 -fopenmp -o sqfree_weird_search sqfree_weird_search.c -lm
 * Usage: ./sqfree_weird_search k PLIM [--even] [--out FILE] [--threads T]
 *        [--verify X] [--bitlim X] [--fallback-bits X] [--only FLAGGED_FILE] [--dump-cores]
 * PLIM = sieve limit; must exceed every penultimate prime (the program exits if not).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>

typedef unsigned __int128 u128;
typedef struct { u128 lo, hi; } iv;
typedef struct { iv *a; size_t n, cap; } vec;
typedef struct { u128 S; vec g; } Aset;

static void vpush(vec *v, u128 lo, u128 hi) {
  if (v->n == v->cap) { v->cap = v->cap ? 2 * v->cap : 64; v->a = realloc(v->a, v->cap * sizeof(iv)); if (!v->a) { perror("realloc"); exit(2); } }
  v->a[v->n].lo = lo; v->a[v->n].hi = hi; v->n++;
}
static void vfree(vec *v) { free(v->a); v->a = NULL; v->n = v->cap = 0; }

static char *u128s(u128 x, char *buf) { char t[64]; int i = 0; if (!x) t[i++] = '0'; while (x) { t[i++] = '0' + (int)(x % 10); x /= 10; } int j = 0; while (i) buf[j++] = t[--i]; buf[j] = 0; return buf; }

/* ---------- primes ---------- */
static uint64_t PLIM; static uint8_t *comp; /* comp[i] for odd 2i+1 */
static int EVEN = 0;
static int isp_small(uint64_t n) { if (n < 2) return 0; if (n == 2) return 1; if (!(n & 1)) return 0; if (n > PLIM) { fprintf(stderr, "PLIM too small (%llu)\n", (unsigned long long)n); exit(3); } return !comp[n >> 1]; }
static uint64_t nextp(uint64_t p) { if (p < 2) return EVEN ? 2 : 3; if (p == 2) return 3; uint64_t q = p + 2; if (!(p & 1)) q = p + 1; while (!isp_small(q)) q += 2; return q; }
static void sieve(uint64_t lim) { PLIM = lim; size_t n = lim / 2 + 1; comp = calloc(n, 1); comp[0] = 1; for (uint64_t i = 3; i * i <= lim; i += 2) if (!comp[i >> 1]) for (uint64_t j = i * i; j <= lim; j += 2 * i) comp[j >> 1] = 1; }

/* Miller-Rabin, deterministic for n < 3.317e24 with the first 13 prime bases. */
static u128 mulmod(u128 a, u128 b, u128 m) {
  if (m < ((u128)1 << 64)) return (a * b) % m;
  u128 r = 0; a %= m; b %= m;
  while (b) { if (b & 1) { r += a; if (r >= m) r -= m; } a <<= 1; if (a >= m) a -= m; b >>= 1; }
  return r;
}
static u128 powmod(u128 a, u128 e, u128 m) { u128 r = 1; a %= m; while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; } return r; }
static int isprime_big(u128 n) {
  static const int B[13] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41};
  if (n < 2) return 0;
  for (int i = 0; i < 13; i++) { if (n == (u128)B[i]) return 1; if (n % B[i] == 0) return 0; }
  u128 lim = (u128)3317044064679887385ULL * 1000000ULL + 961981ULL; /* 3317044064679887385961981 */
  if (n >= lim) { fprintf(stderr, "MR bound exceeded\n"); exit(4); }
  u128 d = n - 1; int s = 0; while (!(d & 1)) { d >>= 1; s++; }
  for (int i = 0; i < 13; i++) {
    u128 x = powmod(B[i], d, n);
    if (x == 1 || x == n - 1) continue;
    int ok = 0; for (int r = 1; r < s; r++) { x = mulmod(x, x, n); if (x == n - 1) { ok = 1; break; } }
    if (!ok) return 0;
  }
  return 1;
}

/* ---------- subset-sum sets ---------- */
static int inA(const Aset *A, u128 x) {
  if (x > A->S) return 0;
  u128 y = A->S - x < x ? A->S - x : x;
  size_t lo = 0, hi = A->g.n;
  while (lo < hi) { size_t mid = (lo + hi) / 2; if (A->g.a[mid].hi < y) lo = mid + 1; else hi = mid; }
  if (lo < A->g.n && A->g.a[lo].lo <= y) return 0;
  return 1;
}
/* all gaps of A in [0,S], ascending */
static void full_gaps(const Aset *A, vec *out) {
  out->n = 0;
  for (size_t i = 0; i < A->g.n; i++) vpush(out, A->g.a[i].lo, A->g.a[i].hi);
  for (size_t i = A->g.n; i-- > 0;) {
    u128 lo = A->S - A->g.a[i].hi, hi = A->S - A->g.a[i].lo;
    if (out->n && lo <= out->a[out->n - 1].hi + 1) { if (hi > out->a[out->n - 1].hi) out->a[out->n - 1].hi = hi; }
    else vpush(out, lo, hi);
  }
}
static void member_intervals(const Aset *A, vec *out) {
  vec fg = {0}; full_gaps(A, &fg); out->n = 0; u128 cur = 0;
  for (size_t i = 0; i < fg.n; i++) { if (fg.a[i].lo > cur) vpush(out, cur, fg.a[i].lo - 1); cur = fg.a[i].hi + 1; }
  if (cur <= A->S) vpush(out, cur, A->S);
  vfree(&fg);
}

/* exact bitset DP over all divisors of prod(pr[0..k-1]) */
static void bitset_A(const uint64_t *pr, int k, Aset *out) {
  u128 S = 1; for (int i = 0; i < k; i++) S *= (pr[i] + 1);
  size_t nw = (size_t)(S / 64) + 1; uint64_t *b = calloc(nw, 8); if (!b) { perror("calloc"); exit(2); }
  b[0] = 1;
  int nd = 1 << k; u128 reach = 0;
  for (int msk = 0; msk < nd; msk++) { /* msk = 0 is the divisor 1 */
    uint64_t d = 1; for (int i = 0; i < k; i++) if (msk >> i & 1) d *= pr[i];
    size_t ws = d / 64; int bs = d % 64; reach += d;
    size_t top = (size_t)(reach / 64) + 1; if (top > nw) top = nw;
    for (size_t i = top; i-- > ws;) {
      uint64_t v = b[i - ws] << bs; if (bs && i - ws >= 1) v |= b[i - ws - 1] >> (64 - bs);
      b[i] |= v;
    }
  }
  out->S = S; out->g.n = 0; u128 half = S / 2; u128 start = 0; int ing = 0;
  for (u128 x = 0; x <= half;) {
    uint64_t w = b[(size_t)(x / 64)];
    if ((x % 64) == 0 && x + 63 <= half && ((w == ~0ULL && !ing) || (w == 0 && ing))) { x += 64; continue; }
    int bit = (w >> (x % 64)) & 1;
    if (!bit && !ing) { ing = 1; start = x; }
    if (bit && ing) { ing = 0; vpush(&out->g, start, x - 1); }
    x++;
  }
  if (ing) vpush(&out->g, start, half);
  free(b);
}

static int cmpiv(const void *x, const void *y) { const iv *a = x, *b = y; return a->lo < b->lo ? -1 : a->lo > b->lo; }

typedef struct { unsigned long long verified, sumG, maxG, bitset_ext, interval_ext, fallback_bitset, flagged, cores, ucand, primeq, rescued, weird; u128 maxH; } stats_t;

static u128 BITLIM = (u128)1 << 16;   /* below this, build A exactly by bitset DP */
static u128 VERIFY_LIM = 0;
static u128 FALLBACK_BITS = (u128)1 << 31; /* --fallback-bits X: exact bitset when the AP method gives up */            /* --verify X: cross-check AP method vs bitset for S' <= X */
#define WORK_LIMIT 3000000ULL   /* caps memory at about 100 MB per thread; larger cases are FLAGGED for direct_check */

/* Gaps of T = A + pA (= A(m p)) from the gap list of A, exactly.
 * T = union over member intervals [a,b] of A and member intervals [x,y] of A
 * (the multiplier c) of the families {[pc+a, pc+b] : x <= c <= y}.  A family
 * with b-a+1 >= p (or x = y) is one contiguous interval; "big" ones are merged
 * first, and the remaining "small" families only matter inside the gaps of
 * that union, where their members are enumerated explicitly.               */
static int extend_ap(const Aset *A, uint64_t p, Aset *out, unsigned long long *work) {
  u128 S = A->S, S2 = S * (p + 1), half = S2 / 2;
  vec I = {0}, big = {0}, gb = {0}, all = {0};
  member_intervals(A, &I);
  if (I.n > 1500) { vfree(&I); return 0; } /* too holey for this method: FLAGGED */
  typedef struct { u128 a, b, x, y; } fam;
  fam *sm = malloc(sizeof(fam) * (I.n * I.n + 1)); size_t ns = 0;
  for (size_t i = 0; i < I.n; i++) for (size_t j = 0; j < I.n; j++) {
    u128 a = I.a[i].lo, b = I.a[i].hi, x = I.a[j].lo, y = I.a[j].hi;
    if (b - a + 1 >= p || x == y) vpush(&big, p * x + a, p * y + b);
    else { sm[ns].a = a; sm[ns].b = b; sm[ns].x = x; sm[ns].y = y; ns++; }
  }
  qsort(big.a, big.n, sizeof(iv), cmpiv);
  u128 cur = 0;
  for (size_t i = 0; i < big.n; i++) { if (big.a[i].lo > cur) vpush(&gb, cur, big.a[i].lo - 1); if (big.a[i].hi + 1 > cur) cur = big.a[i].hi + 1; }
  if (cur <= S2) vpush(&gb, cur, S2);
  for (size_t i = 0; i < big.n; i++) vpush(&all, big.a[i].lo, big.a[i].hi);
  for (size_t g = 0; g < gb.n; g++) {
    u128 g1 = gb.a[g].lo, g2 = gb.a[g].hi;
    if (g1 > half) break;
    for (size_t f = 0; f < ns; f++) {
      u128 c0 = g1 > sm[f].b ? (g1 - sm[f].b + p - 1) / p : 0; if (c0 < sm[f].x) c0 = sm[f].x;
      if (g2 < sm[f].a) continue;
      u128 c1 = (g2 - sm[f].a) / p; if (c1 > sm[f].y) c1 = sm[f].y;
      if (c0 > c1) continue;
      *work += (unsigned long long)(c1 - c0 + 1);
      if (*work > WORK_LIMIT) { free(sm); vfree(&I); vfree(&big); vfree(&gb); vfree(&all); return 0; }
      for (u128 c = c0; c <= c1; c++) vpush(&all, p * c + sm[f].a, p * c + sm[f].b);
    }
  }
  qsort(all.a, all.n, sizeof(iv), cmpiv);
  out->S = S2; out->g.n = 0; cur = 0;
  for (size_t i = 0; i < all.n && cur <= half; i++) {
    if (all.a[i].lo > cur) vpush(&out->g, cur, (all.a[i].lo - 1 < half ? all.a[i].lo - 1 : half));
    if (all.a[i].hi + 1 > cur) cur = all.a[i].hi + 1;
  }
  if (cur <= half) vpush(&out->g, cur, half);
  free(sm); vfree(&I); vfree(&big); vfree(&gb); vfree(&all);
  return 1;
}

/* A(m p) from A(m); pr[0..k-1] are the primes of m p (p last). return 0 if unhandled */
static int extend(const Aset *A, const uint64_t *pr, int k, uint64_t p, Aset *out, stats_t *st) {
  u128 S2 = A->S * (p + 1);
  out->g.n = 0;
  if (S2 <= BITLIM) { bitset_A(pr, k, out); st->bitset_ext++; return 1; }
  unsigned long long work = 0;
  if (!extend_ap(A, p, out, &work)) {
    if (S2 <= FALLBACK_BITS) { bitset_A(pr, k, out); st->fallback_bitset++; return 1; }
    st->flagged++; return 0;
  }
  st->interval_ext++;
  if (S2 <= VERIFY_LIM) {
    Aset C = {0}; bitset_A(pr, k, &C); st->verified++;
    int same = C.S == out->S && C.g.n == out->g.n;
    for (size_t i = 0; same && i < C.g.n; i++) same = C.g.a[i].lo == out->g.a[i].lo && C.g.a[i].hi == out->g.a[i].hi;
    if (!same) { fprintf(stderr, "VERIFY MISMATCH at p=%llu k=%d\n", (unsigned long long)p, k); exit(5); }
    vfree(&C.g);
  }
  return 1;
}

static FILE *OUT;
static int DUMP = 0; /* --dump-cores: print every core reaching the final stage */
static void report(const char *tag, const uint64_t *pr, int k, u128 q, u128 S, u128 D, u128 E) {
  char b1[64], b2[64], b3[64], b4[64];
  #pragma omp critical(out)
  {
    fprintf(OUT, "%s primes=", tag);
    for (int i = 0; i < k; i++) fprintf(OUT, "%llu,", (unsigned long long)pr[i]);
    fprintf(OUT, "%s S_core=%s D_core=%s E=%s\n", u128s(q, b1), u128s(S, b2), u128s(D, b3), u128s(E, b4));
    fflush(OUT);
  }
}

/* final prime stage for deficient core m with primes pr[0..k-1] */
static void last_stage(const uint64_t *pr, int k, u128 m, const Aset *A, stats_t *st) {
  u128 S = A->S, D = 2 * m - S, P = pr[k - 1];
  st->cores++;
  if (DUMP) { report("CORE", pr, k, 0, A->S, 2 * m - A->S, 0); } st->sumG += A->g.n; if (A->g.n > st->maxG) st->maxG = A->g.n;
  u128 H = A->g.n ? A->g.a[A->g.n - 1].hi + 1 : 0; if (H > st->maxH) st->maxH = H;
  if (S <= D * (P + 1)) return; /* no q > P keeps abundance */
  u128 umax = S - D * (P + 1), mod2 = 2 * D, r = (S - D) % mod2;
  vec fg = {0}; full_gaps(A, &fg);
  for (size_t i = 0; i < fg.n; i++) {
    u128 lo = fg.a[i].lo < 1 ? 1 : fg.a[i].lo, hi = fg.a[i].hi < umax ? fg.a[i].hi : umax;
    if (lo > hi) continue;
    u128 u = lo + ((r + mod2 - lo % mod2) % mod2);
    for (; u <= hi; u += mod2) {
      st->ucand++;
      u128 q = (S - u) / D;
      if (q <= P || !isprime_big(q)) continue;
      st->primeq++;
      int ok = 0;
      for (u128 c = 1; c * q <= u; c++) if (inA(A, c) && inA(A, u - c * q)) { ok = 1; break; }
      if (ok) st->rescued++;
      else { st->weird++; report("WEIRD", pr, k, q, S, D, u); }
    }
  }
  vfree(&fg);
}

static int K;

/* r = primes still to choose; pr[0..d-1] chosen; returns 0 if any flagged */
static void rec(uint64_t *pr, int d, u128 m, const Aset *A, stats_t *st) {
  int r = K - d;
  u128 S = A->S;
  if (r == 1) { last_stage(pr, d, m, A, st); return; }
  uint64_t last = d ? pr[d - 1] : 0;
  if (r == 2) {
    u128 D = 2 * m - S;
    long double s = (long double)S, dd = (long double)D;
    u128 pmax = (u128)((s + sqrtl(s * (s + dd))) / dd) + 2; /* (Dp-S)^2 < S(S+D), padded */
    if (pmax > PLIM) { fprintf(stderr, "PLIM too small for penultimate bound %llu\n", (unsigned long long)pmax); exit(3); }
    for (uint64_t p = nextp(last); p <= (uint64_t)pmax; p = nextp(p)) {
      if (S * (p + 1) >= 2 * m * p) continue; /* core must be deficient */
      pr[d] = p; Aset B = {0}; if (extend(A, pr, d + 1, p, &B, st)) last_stage(pr, d + 1, m * p, &B, st);
      else report("FLAGGED", pr, d + 1, 0, B.S, 0, 0);
      vfree(&B.g);
    }
    return;
  }
  uint64_t win[64]; uint64_t e = last;
  for (int i = 0; i < r; i++) { e = nextp(e); win[i] = e; }
  for (;;) {
    long double ratio = (long double)S / (long double)m;
    for (int i = 0; i < r; i++) ratio *= (long double)(win[i] + 1) / (long double)win[i];
    if (ratio <= 2.0L - 1e-12L) break;
    uint64_t p = win[0];
    memmove(win, win + 1, (r - 1) * sizeof(uint64_t)); e = nextp(e); win[r - 1] = e;
    if (S * (p + 1) >= 2 * m * p) continue;
    pr[d] = p; Aset B = {0};
    if (extend(A, pr, d + 1, p, &B, st)) rec(pr, d + 1, m * p, &B, st);
    else report("FLAGGED", pr, d + 1, 0, B.S, 0, 0);
    vfree(&B.g);
  }
}

/* collect prefixes with K-2 primes (serial) */
typedef struct { uint64_t pr[16]; } pref_t;
static pref_t *PL; static size_t NPL, CPL;
static void collect(uint64_t *pr, int d, u128 m, u128 S, int target) {
  if (d == target) { if (NPL == CPL) { CPL = CPL ? 2 * CPL : 1024; PL = realloc(PL, CPL * sizeof(pref_t)); } memcpy(PL[NPL].pr, pr, sizeof(uint64_t) * 16); NPL++; return; }
  int r = K - d; uint64_t last = d ? pr[d - 1] : 0; uint64_t win[64], e = last;
  for (int i = 0; i < r; i++) { e = nextp(e); win[i] = e; }
  for (;;) {
    long double ratio = (long double)S / (long double)m;
    for (int i = 0; i < r; i++) ratio *= (long double)(win[i] + 1) / (long double)win[i];
    if (ratio <= 2.0L - 1e-12L) break;
    uint64_t p = win[0];
    memmove(win, win + 1, (r - 1) * sizeof(uint64_t)); e = nextp(e); win[r - 1] = e;
    if (S * (p + 1) >= 2 * m * p) continue;
    pr[d] = p; collect(pr, d + 1, m * p, S * (p + 1), target);
  }
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: %s k PLIM [--even] [--out FILE] [--threads T]\n", argv[0]); return 1; }
  K = atoi(argv[1]); uint64_t plim = strtoull(argv[2], 0, 10); const char *outf = NULL, *onlyf = NULL; int T = 4;
  for (int i = 3; i < argc; i++) {
    if (!strcmp(argv[i], "--even")) EVEN = 1;
    else if (!strcmp(argv[i], "--out")) outf = argv[++i];
    else if (!strcmp(argv[i], "--threads")) T = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--dump-cores")) DUMP = 1;
    else if (!strcmp(argv[i], "--fallback-bits")) FALLBACK_BITS = (u128)strtoull(argv[++i], 0, 10);
    else if (!strcmp(argv[i], "--only")) onlyf = argv[++i];
    else if (!strcmp(argv[i], "--verify")) VERIFY_LIM = (u128)strtoull(argv[++i], 0, 10);
    else if (!strcmp(argv[i], "--bitlim")) BITLIM = (u128)strtoull(argv[++i], 0, 10);
  }
  sieve(plim);
  OUT = outf ? fopen(outf, "a") : stdout;
  /* checkpoint: skip prefix indices already marked DONE in the output file */
  char *done = NULL;
  int target = K >= 2 ? K - 2 : 0;
  uint64_t pr0[16] = {0};
  collect(pr0, 0, 1, 1, target);
  done = calloc(NPL + 1, 1);
  if (outf) { FILE *f = fopen(outf, "r"); char line[4096]; while (f && fgets(line, sizeof line, f)) { unsigned long long ix; if (sscanf(line, "DONE %llu", &ix) == 1 && ix < NPL) done[ix] = 1; } if (f) fclose(f); }
  if (onlyf) { /* restrict to the (K-2)-prime prefixes listed in FLAGGED lines of onlyf */
    char *want = calloc(NPL + 1, 1); FILE *g = fopen(onlyf, "r"); char ln[4096]; size_t nw = 0;
    while (g && fgets(ln, sizeof ln, g)) {
      char *s = strstr(ln, "primes="); if (!s || strncmp(ln, "FLAGGED", 7)) continue; s += 7;
      uint64_t t[16] = {0}; int j = 0; while (*s && *s != ' ' && j < 16) { uint64_t v = strtoull(s, &s, 10); if (v) t[j++] = v; if (*s == ',') s++; }
      if (j != target) { fprintf(stderr, "--only: tuple of length %d unsupported\n", j); return 6; }
      for (size_t ix = 0; ix < NPL; ix++) if (!memcmp(PL[ix].pr, t, sizeof(uint64_t) * target)) { if (!want[ix]) nw++; want[ix] = 1; }
    }
    if (g) fclose(g);
    for (size_t ix = 0; ix < NPL; ix++) if (!want[ix]) done[ix] = 1;
    fprintf(stderr, "--only: %zu prefixes selected\n", nw);
  }
  fprintf(stderr, "k=%d prefixes_with_%d_primes=%zu even=%d\n", K, target, NPL, EVEN);
  stats_t tot = {0};
  omp_set_num_threads(T);
  #pragma omp parallel for schedule(dynamic, 1)
  for (size_t ix = 0; ix < NPL; ix++) {
    if (done[ix]) continue;
    stats_t st = {0}; uint64_t pr[16]; memcpy(pr, PL[ix].pr, sizeof pr);
    Aset A = {0}; A.S = 1; u128 m = 1; /* A(1) = {0,1}: no gaps */
    int ok = 1;
    for (int i = 0; i < target; i++) { Aset B = {0}; if (!extend(&A, pr, i + 1, pr[i], &B, &st)) { ok = 0; report("FLAGGED", pr, i + 1, 0, 0, 0, 0); vfree(&B.g); break; } vfree(&A.g); A = B; m *= pr[i]; }
    if (ok) rec(pr, target, m, &A, &st);
    vfree(&A.g);
    char hb[64];
    #pragma omp critical(out)
    {
      fprintf(OUT, "DONE %zu prefix=", ix); for (int i = 0; i < target; i++) fprintf(OUT, "%llu,", (unsigned long long)pr[i]);
      fprintf(OUT, " sumG=%llu maxG=%llu cores=%llu ucand=%llu primeq=%llu rescued=%llu weird=%llu flagged=%llu bitset=%llu apext=%llu fallback=%llu verified=%llu maxH=%s\n",
        st.sumG, st.maxG, st.cores, st.ucand, st.primeq, st.rescued, st.weird, st.flagged, st.bitset_ext, st.interval_ext, st.fallback_bitset, st.verified, u128s(st.maxH, hb));
      fflush(OUT);
      tot.sumG += st.sumG; if (st.maxG > tot.maxG) tot.maxG = st.maxG; tot.cores += st.cores; tot.ucand += st.ucand; tot.primeq += st.primeq; tot.rescued += st.rescued; tot.weird += st.weird; tot.flagged += st.flagged;
      tot.bitset_ext += st.bitset_ext; tot.interval_ext += st.interval_ext; tot.fallback_bitset += st.fallback_bitset; tot.verified += st.verified; if (st.maxH > tot.maxH) tot.maxH = st.maxH;
    }
  }
  char hb[64];
  fprintf(stderr, "this run: sumG=%llu maxG=%llu cores=%llu ucand=%llu primeq=%llu rescued=%llu weird=%llu flagged=%llu bitset=%llu apext=%llu fallback=%llu verified=%llu maxH=%s\n",
    tot.sumG, tot.maxG, tot.cores, tot.ucand, tot.primeq, tot.rescued, tot.weird, tot.flagged, tot.bitset_ext, tot.interval_ext, tot.fallback_bitset, tot.verified, u128s(tot.maxH, hb));
  return 0;
}
