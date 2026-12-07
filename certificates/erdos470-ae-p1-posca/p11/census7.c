#include <stdio.h>
#include <stdlib.h>
#define MAXP 700
#define MAXO 8
int np, P[MAXP], no[MAXP], E[MAXP][MAXO]; double LO[MAXP][MAXO], HI[MAXP][MAXO], SAT[MAXP], LOMIN[MAXP];
double lt = 0.0064098907260946003266670975822, band = 1e-9;
long long nodes=0, leaves=0, certlow=0, certhigh=0, band_leaves=0; int maxq=0, reached_end=0;
int si[7], so[7]; FILE *out;
void rec(int k, int i0, double lo, double hi){
  nodes++;
  int left = 7-k;
  for(int i=i0;i<np;i++){
    if(i+left>np){reached_end=1;break;}
    double up = hi; for(int j=0;j<left;j++) up += SAT[i+j];
    if(up < lt-band) break;
    if(lo + LOMIN[i] > lt+band) continue;
    double restup = 0; for(int j=1;j<left;j++) restup += SAT[i+j];
    for(int o=0;o<no[i];o++){
      double nlo=lo+LO[i][o], nhi=hi+HI[i][o];
      if(nlo > lt+band) break;
      if(nhi + restup < lt-band) continue;
      si[k]=i; so[k]=o;
      if(left==1){
        leaves++;
        if(nlo>lt+band) certhigh++; else if(nhi<lt-band) certlow++;
        else { band_leaves++; if(P[i]>maxq) maxq=P[i];
          for(int j=0;j<7;j++) fprintf(out,"%d %d%s", P[si[j]], E[si[j]][so[j]], j<6?" ":"\n"); }
      } else rec(k+1,i+1,nlo,nhi);
    }
  }
}
int main(int argc,char**argv){
  if(argc>1) lt=atof(argv[1]);
  const char*of = argc>2?argv[2]:"band_leaves.txt";
  FILE *f=fopen("tab.txt","r"); fscanf(f,"%d",&np);
  for(int i=0;i<np;i++){ fscanf(f,"%d %d",&P[i],&no[i]); LOMIN[i]=1e9;
    for(int o=0;o<no[i];o++){ fscanf(f,"%d %lf %lf",&E[i][o],&LO[i][o],&HI[i][o]); if(LO[i][o]<LOMIN[i]) LOMIN[i]=LO[i][o]; if(HI[i][o]>SAT[i]) SAT[i]=HI[i][o]; } }
  out=fopen(of,"w");
  rec(0,0,0.0,0.0);
  fclose(out);
  printf("nodes %lld leaves %lld certlow %lld certhigh %lld band_leaves %lld maxq_in_band %d reached_end %d\n",nodes,leaves,certlow,certhigh,band_leaves,maxq,reached_end);
  return 0;
}
