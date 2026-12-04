#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <fstream>
#include <cstdint>
#include <cstdlib>
using namespace std;
using Z=mpz_class;
Z gcdz(const Z&a,const Z&b){Z d;mpz_gcd(d.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return d;}
struct Box{Z h,s,A,B,fix;array<Z,11>powers;int active;unsigned parity{};};
unsigned long long nodes=0, pairs=0, splits=0, tested=0; uint64_t multiples[64]; int hits=0,pr[11]={3,5,7,11,13,17,19,23,29,31,0};
#include "smooth-exterior-characters.hpp"
ExteriorCharacters characters;
vector<bool> sieve;
bool primepossible(const Z& r){
 if(r.fits_ulong_p() && r.get_ui()<sieve.size())return sieve[r.get_ui()];
 return mpz_probab_prime_p(r.get_mpz_t(),5)>0;
}
void check(Box b,int q,uint64_t mask){
 ++nodes;
 if(b.s>=2*b.h)return;
 Z gg=gcdz(b.h,b.fix);if(gg>45)return;mask&=multiples[gg.get_ui()];
 if(mpz_even_p(b.fix.get_mpz_t()))mask&=0x5555555555555555ULL;
 if(mpz_divisible_ui_p(b.fix.get_mpz_t(),4))mask&=0x4444444444444444ULL;
 if(!mask)return; int T=63-__builtin_clzll(mask);
 for(int i=0;i<11;++i)if((b.active>>i&1) && b.powers[i]==1 && pr[i]<=45 && !(mask & multiples[pr[i]]) && mpz_divisible_ui_p(b.fix.get_mpz_t(),pr[i])){
  b.A*=pr[i]-1;b.B*=pr[i];b.active^=1<<i;
 }
 if(b.A*(q+2)<=2*b.B*(q+1))return;
 Z gap=2*b.B-b.A;
 if(gap>0){
  Z d=2*b.h-b.s;
  Z lo=(b.s-T+d-1)/d;if(lo<=q)lo=q+1;
  Z hi=(2*b.B-1)/gap;
  if(lo>hi)return;
  if(hi-lo<=9 || !b.active){
   bool undecided=false;
   if(mpz_even_p(lo.get_mpz_t()))++lo;
   for(Z r=lo;r<=hi && !undecided;r+=2){
    if(!primepossible(r)||mpz_divisible_p(b.fix.get_mpz_t(),r.get_mpz_t())||b.A*r<=2*b.B*(r-1))continue;
    auto local=characters.allowed(r,b.active,b.parity,mask);
    if(!local[0]&&!local[1])continue;
    Z X=1,Zr=1;
    for(int a=1;;++a){
     X*=r;Zr+=X;
     Z E=b.s*Zr-2*b.h*X;
     if(E>T)break;
     if(b.A*Zr<=2*b.B*X)continue;
     if(!local[a&1])continue;
     if(b.active){undecided=true;break;}
     if(E>0&&(local[a&1]>>E.get_ui()&1)){cout<<"HIT "<<E<<" "<<b.h<<" "<<q<<" "<<r<<" "<<a<<endl;++hits;}
     if(E>=0 && r*E+b.s>T)break;
    }
   }
   if(!undecided)return;
  }
 }
 if(!b.active){cerr<<"error"<<endl;exit(3);}
 int j=-1;Z power;
 for(int i=0;i<11;++i)if(b.active>>i&1){Z z=b.powers[i]*pr[i];if(j<0||z<power){power=z;j=i;}}
 unsigned p=pr[j];Z sig=(power-1)/(p-1);
 Box fixed=b;fixed.active^=1<<j;fixed.fix*=sig;
 {fixed.A*=power-1;fixed.B*=power;Z g=gcdz(fixed.A,fixed.B);fixed.A/=g;fixed.B/=g;check(fixed,q,mask);}
 b.parity^=1U<<j;b.h*=p;b.powers[j]*=p;b.s/=sig;b.s*=(p*power-1)/(p-1);check(b,q,mask);
}
int main(int argc,char**argv){
 int jmin=atoi(argv[2]),jmax=atoi(argv[3]),qmin=atoi(argv[4]),qmax=atoi(argv[5]);
 ifstream ss(argv[1]);int j;Z h,s,A,B,fi;array<int,10> es;int mask;
 sieve.assign(qmax+1,true);sieve[0]=sieve[1]=false;for(int i=2;i*(long long)i<=qmax;++i)if(sieve[i])for(int j=i*i;j<=qmax;j+=i)sieve[j]=false;
 uint64_t requested=stoull(argv[6]);assert(!(requested&~(263232ULL|(1ULL<<30))));for(int i=1;i<=45;++i)for(int t=i;t<=45;t+=i)multiples[i]|=1ULL<<t;
 while(ss>>j>>h>>s>>A>>B>>fi){
  for(int &v:es)ss>>v;uint64_t accepted;ss>>mask>>accepted;accepted&=requested;if(!accepted)continue;if(j<jmin||j>jmax)continue;
  auto start=nodes;auto startpairs=pairs;
  Z d=2*h-s;Z begin=(s+d-1)/d;
  if(begin<qmin)begin=qmin;
  int cap=min<unsigned long>(qmax,mpz_class((4*B-1)/(2*B-A)).get_ui());
  Box base{h,s,A,B,fi,{},mask+1024};
  characters.begin(fi,es,mask,pr);
  for(int i=0;i<10;++i)base.parity|=(es[i]%2)<<i;
  for(int i=0;i<10;++i)mpz_ui_pow_ui(base.powers[i].get_mpz_t(),pr[i],es[i]);
  if(begin<=cap)for(int q=begin.get_ui();q<=cap;++q)if(sieve[q] && !mpz_divisible_ui_p(fi.get_mpz_t(),q) && A*q*(q+2)>2*B*(q-1)*(q+1)){
   pr[10]=q;characters.begin_smaller_prime(q);Box b=base;b.parity|=1024;b.h*=q;b.s*=q+1;b.A*=q;b.B*=q-1;b.powers[10]=q;check(b,q,accepted);++pairs;
  }
  cout<<j<<" "<<cap<<" "<<pairs-startpairs<<" "<<nodes-start<<" total "<<pairs<<" "<<nodes<<" hits "<<hits<<endl;
 }
}
