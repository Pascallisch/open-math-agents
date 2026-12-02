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
struct Run{
  Z limit;
  unsigned k;
  unsigned long long count=0, terminals=0;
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
      if(need && (s-4)%d==0)qs.push_back((s-4)/d);
      Z q=s/d+1;
      if(d*q<2*m)qs.push_back(q);
      for(const Z& b:qs){
        if(b<=last || b%2==0 || (need && b%12!=1) || common(m*s,b)!=1)continue;
        Z v=1,sum=1;unsigned e=0;
        while(v*m*b<=limit){
          v*=b;sum+=v;++e;
          if((need?e%4==1:e%2==0) && sum*s==2*m*v+4){
            cerr<<"Integral final base; factor before reporting: "<<m<<" base "<<b<<" exponent "<<e<<" n="<<m*v<<"\n";
            abort();
          }
        }
      }
      return;
    }
    for(U p=after(last);m*zp(p,2*r-(need?1:0))<=limit && s*zp(p,r)>2*m*zp(p-1,r);p=after(p)){
      if(s%p==0)continue;
      for(bool pick:{false,true}){
        if(pick && (!need || p%12!=1 || common(m,Z(p+1))!=1))continue;
        bool waiting=need && !pick;
        Z v=zp(p,pick?1:2),step=zp(p,pick?4:2),minTail=lower(p,r-1,waiting);
        while(m*v*minTail<=limit){
          Z sig=(v*p-1)/(p-1);
          if(common(m,sig)==1)visit(m*v,s*sig,p,r-1,waiting);
          v*=step;
        }
      }
    }
  }
  void all(){
    for(k=10;lower(3,k,true)<=limit;++k){count=0;terminals=0;visit(1,1,3,k,true);cout<<"k "<<k<<" all prefixes "<<count<<" terminal prefixes "<<terminals<<endl;}
    cout<<"first impossible k "<<k<<" minimum "<<lower(3,k,true)<<endl;
  }
};
int main(int argc,char**argv){if(argc!=2)return 1;unsigned digits=stoul(argv[1]);assert(1<=digits && digits<=75);Run r(digits);r.all();}
