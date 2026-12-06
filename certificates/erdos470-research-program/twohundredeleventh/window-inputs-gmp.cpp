// Independent GMP necessary candidate generator. "probably prime" positives
// are retained; a negative proves compositeness. Maximal root is exact.
#include <gmpxx.h>
#include <iostream>
#include <cassert>
#include <vector>
bool prime(unsigned long n) {
  if(n<2) return false;
  for(unsigned long d=2;d*d<=n;++d) if(n%d==0)return false;
  return true;
}
mpz_class R(const mpz_class& x,unsigned long q) {
  mpz_class z;mpz_pow_ui(z.get_mpz_t(),x.get_mpz_t(),q);
  return (z-1)/(x-1);
}
std::pair<mpz_class,unsigned long> root(const mpz_class& V) {
  auto v=V; unsigned long e=1;
  if(!mpz_perfect_power_p(v.get_mpz_t()))return {v,e};
  for(unsigned long s=2;s<mpz_sizeinbase(v.get_mpz_t(),2);++s) if(prime(s)) {
    mpz_class r;
    while(mpz_root(r.get_mpz_t(),v.get_mpz_t(),s)) {v=r;e*=s;}
  }
  assert(!mpz_perfect_power_p(v.get_mpz_t()));
  return {v,e};
}
int main() {
  std::vector<unsigned long> P;
  for(unsigned long x=3;x<=15991;x+=2) if(prime(x))P.push_back(x);
  mpz_class max("1000000000000000000000000000000");
  for(unsigned long q=3;q<=65;q+=2) if(prime(q)) {
    for(unsigned long x:P) {
      mpz_class A=R(mpz_class(x),q);
      if(A>max)break;
      if(A>313 && mpz_probab_prime_p(A.get_mpz_t(),25)>0)
        std::cout<<"pure "<<A<<" "<<x<<" "<<q<<"\n";
    }
  }
  for(unsigned long q=3;q<=19;q+=2) if(prime(q)) for(unsigned long x:P) {
    if(x%q==1)continue;
    mpz_class A=R(mpz_class(x),q);
    if(A<=313 || !mpz_probab_prime_p(A.get_mpz_t(),25))continue;
    mpz_class X;mpz_ui_pow_ui(X.get_mpz_t(),x,q);
    auto [B,e]=root(R(X,q));
    if(B<=313 || B%(2*q*q)!=1 || !mpz_probab_prime_p(B.get_mpz_t(),25))continue;
    std::cout<<"square "<<x<<" "<<q<<" "<<A<<" "<<B<<" "<<e<<"\n";
  }
}
