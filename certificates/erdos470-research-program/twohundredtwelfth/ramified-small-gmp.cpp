// R212. Exhausts ramified even bases <=100000. No true output primality used.
#include <gmpxx.h>
#include <cassert>
#include <cmath>
#include <iostream>
#include <vector>
#include <map>
#include <set>
bool prime(unsigned n) {
  if(n<2)return false;
  for(unsigned d=2;d*d<=n;++d)if(n%d==0)return false;
  return true;
}
mpz_class power(unsigned b,unsigned n) {
  mpz_class z;mpz_ui_pow_ui(z.get_mpz_t(),b,n);return z;
}
mpz_class R(unsigned b,unsigned n) {return (power(b,n)-1)/(b-1);}
int main() {
  std::set<unsigned> P;
  for(unsigned p=3;p<=100000;p+=2)if(prime(p))P.insert(p);
  std::map<unsigned,std::pair<unsigned,unsigned>> A;
  for(unsigned b:P) {
    if(b*b+b+1>49999)break;
    for(unsigned n : {3,5,7}) {
      auto t=R(b,n); if(t>49999)break;
      if(t>313&&P.count(t.get_ui()))assert(A.emplace(t.get_ui(),std::make_pair(b,n)).second);
    }
  }
  unsigned rows=0,powers=0,pureA=0,pureB=0,base_tests=0;
  for(unsigned q:P) {
    if(q<=313)continue;
    if(q>=50000)break;
    for(unsigned x=2*q+1;x<=100000;x+=2*q)if(P.count(x)) {
      ++rows;
      const mpz_class W=R(x,q);
      assert(W%q==0);
      mpz_class U=W/q;
      assert(U%q==1);
      if(mpz_perfect_power_p(U.get_mpz_t())) {
        ++powers; std::cout<<"power exception "<<q<<" "<<x<<"\n"; continue;
      }
      if(!A.count(q))continue;
      ++pureA;
      std::cout<<"pure A compatible base test "<<q<<" "<<x<<"\n";
      for(unsigned y:P) {
        if(y==x||y==A[q].first||mpz_fdiv_ui(U.get_mpz_t(),y)!=1)continue;
        ++base_tests;
        long exp;
        const double c=mpz_get_d_2exp(&exp,U.get_mpz_t());
        unsigned k=unsigned((std::log(c)+exp*std::log(2.0))/std::log(double(y)));
        auto F=power(y,k);
        while(F>U){--k;F/=y;}
        while(F*y<=U){++k;F*=y;}
        assert(F<U && U<F*y);
        // The floating estimate is not a certification step. The inequalities above are.
        if(prime(k+1) && F*y==(y-1)*U+1) {
          ++pureB;std::cout<<"pure B compatible "<<q<<" "<<x<<" "<<y<<" "<<k+1<<"\n";
        }
      }
    }
  }
  std::cout<<"rows "<<rows<<" exact perfect powers "<<powers<<" possible pure A "<<pureA
           <<" inverse exponent tests "<<base_tests<<" pure B partners "<<pureB<<"\n";
  assert(rows==4912 && A.size()==12 && powers==0 && pureA==26 && pureB==0);
}
