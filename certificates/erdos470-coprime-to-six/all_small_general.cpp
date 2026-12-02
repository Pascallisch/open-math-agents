// Enumerate sorted actual prime powers, solving the last base rather than bounding its magnitude.
#include <cassert>
#include <iostream>
#include <algorithm>
#include <unordered_map>
#include <vector>
#include <gmpxx.h>
using Z=mpz_class;
using U=unsigned long;
using namespace std;
Z common(const Z& a,const Z& b){Z result;mpz_gcd(result.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return result;}
bool prime(U n){
  if(n==2)return true;
  if(n<2 || n%2==0)return false;
  for(U d=3;d<=n/d;d+=2)if(n%d==0)return false;
  return true;
}
Z zp(U b,unsigned e){Z r=1;while(e--)r*=b;return r;}
const U excess_max=262144;
struct Run{
  Z limit;
  unsigned long long semiperfect=0;
  unsigned k;
  unsigned long long count=0, terminals=0, feasible=0;
  vector<pair<U,unsigned>> history;
  unordered_map<U,U> nextprime;
  explicit Run(unsigned digits):limit(zp(10,digits)){}
  U after(U p){
    auto found=nextprime.find(p);
    if(found!=nextprime.end())return found->second;
    U q=p+2;while(!prime(q))q+=2;nextprime.emplace(p,q);return q;
  }
  Z lower(U p,unsigned r,bool need){
    Z result=1;
    while(r){--r;p=after(p);result*=p;if(r || !need)result*=p;}
    return result;
  }
  void visit(const Z&m,const Z&s,U last,unsigned r,bool need){
    if(m*lower(last,r,need)>limit)return;
    if(s>=2*m)return;
    ++count;
    if(r==1){
      ++terminals;
      Z d=2*m-s;
      vector<Z> qs;
      assert(s>excess_max);
      if(need){
        Z lo=(s-excess_max+d-1)/d, hi=(s-1)/d;
        if(lo<=last)lo=last+1;
        lo+=(1+4-mpz_fdiv_ui(lo.get_mpz_t(),4))%4;
        for(Z cand=lo;cand<=hi;cand+=4)qs.push_back(cand);
      }
      Z q=s/d+1;
      if(d*q<2*m && (qs.empty() || qs.back()!=q))qs.push_back(q);
      for(const Z& b:qs){
        if(b<=last || b%2==0 || (need && b%4!=1))continue;
        Z v=1,sum=1;unsigned e=0;
        while(v*m*b<=limit){
          v*=b;sum+=v;++e;
          Z excess=sum*s-2*m*v;
          if((need?e%4==1:e%2==0) && excess>0 && excess<=excess_max){
            ++feasible;
            U E=excess.get_ui();
            vector<U> divisors{1};
            auto extend=[&](U p,unsigned power){
              size_t original=divisors.size();U term=1;
              for(unsigned z=1;z<=power && term<=E/p;++z){
                term*=p;
                for(size_t i=0;i<original;++i)if(divisors[i]<=E/term)divisors.push_back(divisors[i]*term);
              }
            };
            for(auto block:history) extend(block.first,block.second);
            if(b<=E)extend(b.get_ui(),e);
            Z sums=1,mask=(Z(1)<<(E+1))-1;
            for(auto div:divisors){
              sums|=(sums<<div)&mask;
              if(mpz_tstbit(sums.get_mpz_t(),E))break;
            }
            if(mpz_tstbit(sums.get_mpz_t(),E))++semiperfect;
            else{
              cerr<<"odd weird candidate; certify final base: n="<<m*v<<" q="<<b<<" exp="<<e<<" E="<<E<<" prefix";
              for(auto block:history)cerr<<" "<<block.first<<"^"<<block.second;
              cerr<<endl;abort();
            }
          }
        }
      }
      return;
    }
    for(U p=after(last);m*zp(p,2*r-(need?1:0))<=limit && s*zp(p,r)>2*m*zp(p-1,r);p=after(p)){
      for(bool pick:{false,true}){
        if(pick && (!need || p%4!=1))continue;
        bool waiting=need && !pick;
        unsigned exp=pick?1:2;Z v=zp(p,exp),step=zp(p,pick?4:2),minTail=lower(p,r-1,waiting);
        while(m*v*minTail<=limit){
          Z sig=(v*p-1)/(p-1);
          {history.emplace_back(p,exp);visit(m*v,s*sig,p,r-1,waiting);history.pop_back();}
          v*=step;exp+=pick?4:2;
        }
      }
    }
  }
  void all(){
    for(k=7;lower(3,k,true)<=limit;++k){count=0;terminals=0;feasible=0;semiperfect=0;visit(1,1,3,k,true);cout<<"k "<<k<<" all prefixes "<<count<<" terminal prefixes "<<terminals<<" small-excess integer cases "<<feasible<<" represented "<<semiperfect<<endl;}
    cout<<"first impossible k "<<k<<" minimum "<<lower(3,k,true)<<endl;
  }
};
int main(int argc,char**argv){if(argc!=2)return 1;unsigned digits=stoul(argv[1]);assert(1<=digits && digits<=75);Run r(digits);r.all();}
