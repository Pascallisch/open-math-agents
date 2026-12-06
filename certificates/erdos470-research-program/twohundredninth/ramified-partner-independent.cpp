// Independent length-first prime-field enumeration and GMP exact support comparison.
#include <gmpxx.h>
#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <map>
#include <set>
#include <string>
#include <cassert>

bool prime(int n) {
  if(n<2) return false;
  for(int d=2; d*d<=n; ++d) if(n%d==0) return false;
  return true;
}
int pm(int x,int a,int l) {
  int ret=1;
  for(; a; a>>=1, x=x*x%l) if(a&1) ret=ret*x%l;
  return ret;
}
int generator(int l) {
  std::vector<int> p;
  int n=l-1;
  for(int d=2; d<=n; ++d) if(n%d==0) {
    p.push_back(d); do n/=d; while(n%d==0);
  }
  for(int x=2; x<l; ++x) {
    bool ok=true;
    for(int d:p) if(pm(x,(l-1)/d,l)==1) ok=false;
    if(ok) return x;
  }
  assert(false); return 0;
}
mpz_class rep(int p,int n) {
  mpz_class x; mpz_ui_pow_ui(x.get_mpz_t(),p,n);
  return (x-1)/(p-1);
}
mpz_class residual(int p,int n,int l) {
  mpz_class a=rep(p,n);
  assert(a%l==0);
  mpz_class b,v(l);
  mpz_remove(b.get_mpz_t(),a.get_mpz_t(),v.get_mpz_t());
  return b;
}
bool support(const mpz_class& A,const mpz_class& B) {
  mpz_class g;
  mpz_gcd(g.get_mpz_t(),A.get_mpz_t(),B.get_mpz_t());
  if(g==1) return false;
  // Euclidean removal until the gcd's prime support has been stripped.
  for(mpz_class a : {A,B}) {
    mpz_class d;
    for(;;) {
      mpz_gcd(d.get_mpz_t(),a.get_mpz_t(),g.get_mpz_t());
      if(d==1) break;
      a/=d;
    }
    if(a!=1) return false;
  }
  return true;
}
int main(int argc,char** argv) {
  assert(argc==2);
  std::ifstream in(argv[1]); assert(in.good());
  std::map<int,std::vector<int>> todo;
  int rows=0;
  for(std::string line;std::getline(in,line);) {
    std::istringstream src(line); std::string s; src>>s;
    if(s=="pending") { int l,p;src>>l>>p;todo[l].push_back(p);++rows; }
  }
  assert(rows==293);
  std::set<int> pure;
  for(int p=3;p*p+p+1<=7995;p+=2) if(prime(p))
    for(int d=3; d<=15; d+=2) {
      mpz_class r=rep(p,d);
      if(r>7995) break;
      int a=r.get_ui();
      if(prime(d) && a>313 && prime(a)) pure.insert(a);
    }
  assert((pure==std::set<int>{1093,1723,2801,3541,5113}));
  long checks=0,matches=0;
  const int cap=15991;
  for(const auto& row:todo) {
    const int l=row.first;
    const auto& bases=row.second;
    assert(!pure.count(l) && prime(l));
    std::map<int,int> candidates;
    for(int p=2*l+1;p<=cap;p+=2*l) if(prime(p)) candidates.emplace(p,l);
    const int g=generator(l);
    std::set<int> orders;
    for(int q=3;q<l;q+=2) if(prime(q)) {
      if((l-1)%q==0) orders.insert(q);
      if((l-1)%(q*q)==0) orders.insert(q*q);
    }
    for(int n:orders)
      for(int k=1;k<n;k++) {
        int x=k,y=n; while(y) { int j=x%y; x=y;y=j; }
        if(x!=1) continue;
        int a=pm(g,((l-1)/n)*k,l);
        for(int p=a;p<=cap;p+=l) if(p%2 && prime(p))
          assert(candidates.emplace(p,n).second);
      }
    for(auto [p,n]:candidates) {
      mpz_class V=residual(p,n,l);
      if(V==1) continue;
      for(int r:bases) if(r!=p) {
        mpz_class U=residual(r,l,l);
        ++checks;
        if(support(U,V)) { ++matches; std::cout<<"match "<<l<<" "<<r<<" "<<p<<" "<<n<<"\n"; }
      }
    }
  }
  std::cout<<"independent GMP comparisons "<<checks<<" support matches "<<matches<<"\n";
  assert(checks==65827 && matches==0);
}
