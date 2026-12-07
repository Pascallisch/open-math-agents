/* AE-P13 exact arm sweep, height a=2:  A(t^2+t+1)(r+1)(r+7) = B t^2 r(r+6) + C   (C/GMP port of p13arms2.py).
   usage: p13arm2 TABLE LO HI [nofilter]
   r-arm (r in [LO,HI], r < cut): P=A(r+1)(r+7), T=B r(r+6)-P > 0, n=floor(P/T).  The unique positive real root t* of
     f(t)=T t^2 - P(t+1) + C lies in (P/T, P/T+1) (Terra/director audit), so every integer root is in {n, n+1, n+2};
     test f(t)==0 exactly at those three t >= y (the oracle says only t=n+1, u(n+2)=T+C, can occur).
   t-arm (t in [LO,HI]): S=A(t^2+t+1), D=B t^2-S, D r(r+6) - S(2r+7) + C = 0  <=>  (Dx-S)^2 = S^2 + D(S+9D-C), x=r+3, r >= cut.
   Slots: v = a+b (mod M) over the two CRT half-lists, then residual per-modulus masks.  Output one line per shard. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "gmp.h"
typedef long long ll;
static mpz_t A, B, C, cut, Y;
static char arm;
static ll M, na, nb, *av, *bv;
static int nres; static int resm[64]; static char *resk[64];
static mpz_t P, T, t, t1, f, f1, tmp, S, D, Del, rt, num, r;
static ll lower_idx(ll x){ ll lo=0, hi=nb; while(lo<hi){ ll m=(lo+hi)/2; if(bv[m]<x) lo=m+1; else hi=m; } return lo; }
static void fval(mpz_t out, mpz_t tt){ /* T t^2 - P(t+1) + C */
  mpz_add_ui(out, tt, 1); mpz_mul(out, out, P); mpz_mul(tmp, tt, tt); mpz_mul(tmp, tmp, T); mpz_sub(out, tmp, out); mpz_add(out, out, C); }
static long hits = 0;
static void test(ll v){
  if (arm == 'r') {
    mpz_set_si(r, v);
    mpz_add_ui(tmp, r, 1); mpz_add_ui(P, r, 7); mpz_mul(P, P, tmp); mpz_mul(P, P, A);
    mpz_add_ui(T, r, 6); mpz_mul(T, T, r); mpz_mul(T, T, B); mpz_sub(T, T, P);
    if (mpz_sgn(T) <= 0) return;
    mpz_fdiv_q(t, P, T);
    for (int k = 0; k < 3; k++, mpz_add_ui(t, t, 1)) {
      if (mpz_cmp(t, Y) < 0) continue;
      fval(f, t);
      if (mpz_sgn(f) == 0) { hits++; gmp_printf("HIT r-arm t=%Zd r=%lld\n", t, v); fflush(stdout); }
    }
  } else {
    mpz_set_si(t, v);
    mpz_mul(S, t, t); mpz_add(S, S, t); mpz_add_ui(S, S, 1); mpz_mul(S, S, A);
    mpz_mul(D, t, t); mpz_mul(D, D, B); mpz_sub(D, D, S);
    if (mpz_sgn(D) <= 0) return;
    mpz_mul_ui(Del, D, 9); mpz_add(Del, Del, S); mpz_sub(Del, Del, C); mpz_mul(Del, Del, D); mpz_addmul(Del, S, S);
    if (mpz_sgn(Del) < 0 || !mpz_perfect_square_p(Del)) return;
    mpz_sqrt(rt, Del); mpz_add(num, S, rt);
    if (!mpz_divisible_p(num, D)) return;
    mpz_divexact(r, num, D); mpz_sub_ui(r, r, 3);
    if (mpz_cmp(r, cut) >= 0) { hits++; gmp_printf("HIT t-arm t=%lld r=%Zd\n", v, r); fflush(stdout); }
  }
}
static void readz(FILE *fp, mpz_t z){ char buf[4096]; if(fscanf(fp, "%4095s", buf)!=1) exit(2); mpz_set_str(z, buf, 10); }
int main(int argc, char **argv){
  if (argc < 4) { fprintf(stderr, "usage\n"); return 1; }
  mpz_inits(A, B, C, cut, Y, P, T, t, t1, f, f1, tmp, S, D, Del, rt, num, r, NULL);
  FILE *fp = fopen(argv[1], "r"); char sarm[8];
  readz(fp, A); readz(fp, B); readz(fp, C); readz(fp, cut); readz(fp, Y); if(fscanf(fp, "%7s", sarm)!=1) return 2; arm = sarm[0];
  if (fscanf(fp, "%lld %lld %lld", &M, &na, &nb) != 3) return 2;
  av = malloc(na*sizeof(ll)); bv = malloc(nb*sizeof(ll));
  for (ll i=0;i<na;i++) if(fscanf(fp, "%lld", &av[i])!=1) return 2;
  for (ll i=0;i<nb;i++) if(fscanf(fp, "%lld", &bv[i])!=1) return 2;
  if (fscanf(fp, "%d", &nres)!=1) return 2;
  for (int k=0;k<nres;k++){ resk[k]=malloc(256); if(fscanf(fp, "%d %255s", &resm[k], resk[k])!=2) return 2; }
  fclose(fp);
  int nofilter = argc > 4 && !strcmp(argv[4], "nofilter");
  ll lo = atoll(argv[2]), hi = atoll(argv[3]); long long slots = 0, cand = 0;
  clock_t c0 = clock();
  if (nofilter) { for (ll v=lo; v<=hi; v++) { slots++; test(v); } }
  else {
    for (ll clo = lo; clo <= hi; ) {
     ll chi = hi; if (chi - clo + 1 > M) chi = clo + M - 1;
     ll base = clo - clo % M, lo2 = clo % M, L = chi - clo + 1;
     for (ll i=0;i<na;i++){
      ll a = av[i];
      ll win[3][2] = {{lo2, lo2+L-1}, {lo2+M, lo2+L-1+M}, {lo2-M, lo2+L-1-M}};
      ll shift[3] = {0, -M, M};
      for (int w=0; w<3; w++){
        ll x = win[w][0]-a, z = win[w][1]-a;
        for (ll k = lower_idx(x); k < nb && bv[k] <= z; k++){
          ll v = base + a + bv[k] + shift[w];
          if (v < clo || v > chi) continue;
          cand++;
          int ok = 1;
          for (int q=0;q<nres && ok;q++) if (resk[q][v % resm[q]] != '1') ok = 0;
          if (!ok) continue;
          slots++; test(v);
        }
      }
     }
     clo = chi + 1;
    }
  }
  double secs = (double)(clock()-c0)/CLOCKS_PER_SEC;
  printf("SHARD arm=%c lo=%lld hi=%lld crt_candidates=%lld slots=%lld hits=%ld secs=%.2f us_per_slot=%.3f\n", arm, lo, hi, cand, slots, hits, secs, slots? 1e6*secs/slots:0.0);
  return 0;
}
