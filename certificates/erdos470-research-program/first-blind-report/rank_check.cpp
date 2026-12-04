// Squarefree exact-excess-two check via a hyperbola for the last two primes.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using Z=mpz_class;
using I=unsigned long;
const I limit=12000000;
std::vector<I> primes;
std::vector<I> chosen;
I nodes=0,leaves=0,trials=0,integral=0,large=0;
void setup(){
 std::vector<bool> prime(limit+1,true);
 for(I p=2;p*p<=limit;++p) if(prime[p]) for(I q=p*p;q<=limit;q+=p) prime[q]=false;
 for(I p=3;p<=limit;p+=2) if(prime[p])primes.push_back(p);
}
bool compatible(I p){for(I q:chosen) if((p+1)%q==0)return false;return true;}
void terminal(const Z& h,const Z& s){
 ++leaves;
 Z d=2*h-s, target=2*h*s-2*d, root;
 mpz_sqrt(root.get_mpz_t(),target.get_mpz_t());
 Z hi=(s+root)/d,lo=s/d+1;
 if(hi<=chosen.back())return;
 if(hi>limit){ ++large; std::cout<<"LARGE "<<h<<" "<<s<<" "<<chosen.back()<<" "<<lo<<" "<<hi<<"\n";return;}
 I tiny=std::max(chosen.back()+1,lo.get_ui());
 for(auto it=std::lower_bound(primes.begin(),primes.end(),tiny);it!=primes.end() && *it<=hi.get_ui();++it){
  I p=*it;if(!compatible(p))continue;
  ++trials; Z x=d*p-s;
  if(!mpz_divisible_p(target.get_mpz_t(),x.get_mpz_t()))continue;
  Z z=target/x+s;
  if(!mpz_divisible_p(z.get_mpz_t(),d.get_mpz_t()))continue;
  Z q=z/d;
  if(q<=p || mpz_even_p(q.get_mpz_t()) || mpz_probab_prime_p(q.get_mpz_t(),32)==0)continue;
  bool ok=mpz_fdiv_ui(q.get_mpz_t(),p)!=p-1;
  for(I u:chosen) if(mpz_fdiv_ui(q.get_mpz_t(),u)==u-1)ok=false;
  if(ok){++integral;std::cout<<"CANDIDATE "<<h<<" "<<p<<" "<<q<<"\n";
   assert(s*(p+1)*(q+1)==2*h*p*q+2);}
 }
}
void visit(size_t idx,unsigned t,const Z& h,const Z& s){
 ++nodes;
 if(s>=2*h)return;
 if(t==2){terminal(h,s);return;}
 auto insert=[&](std::vector<I>& w){while(idx<primes.size() && !compatible(primes[idx]))++idx;assert(idx<primes.size());w.push_back(primes[idx++]);};
 std::vector<I> w;Z numer=s,denom=2*h;
 for(unsigned j=0;j<t;++j){insert(w);numer*=w.back()+1;denom*=w.back();}
 for(size_t j=0;numer>denom;++j){
  I p=w[j];chosen.push_back(p);
  visit(std::upper_bound(primes.begin(),primes.end(),p)-primes.begin(),t-1,h*p,s*(p+1));chosen.pop_back();
  numer/=p+1;denom/=p;insert(w);numer*=w.back()+1;denom*=w.back();
 }
}
int main(int argc,char** argv){
 assert(argc==2);
 unsigned k=std::stoul(argv[1]);assert(k>=3);
 setup();visit(0,k,1,1);
 std::cout<<"rank "<<k<<" nodes "<<nodes<<" two_prime_prefixes "<<leaves<<" direct_divisor_tests "<<trials<<" large_intervals "<<large<<" candidates "<<integral<<"\n";
}
