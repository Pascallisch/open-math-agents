// Enumerate every terminal interval for odd squarefree coprime-index abundance.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using Z=mpz_class;
using I=unsigned long;
constexpr I sieve_limit=250000000;
std::vector<unsigned> primes;
std::vector<I> path,best_path;
std::array<I,26> terminal_count{};
struct Range {std::array<I,26> lo{},hi{};std::uint64_t count=0;};
std::map<std::vector<I>,Range> groups;
Z best=0,floor_bound=0;
I prime_checks=0,pruned_abundant=0;
I compatibility_limit=~I(0);
void init(){
 std::vector<bool> mark(sieve_limit/2+1,true);
 for(I p=3;p*p<=sieve_limit;p+=2) if(mark[p/2])
  for(I q=p*p;q<=sieve_limit;q+=2*p)mark[q/2]=false;
 for(I p=3;p<=sieve_limit;p+=2)if(mark[p/2])primes.push_back(p);
}
bool allowed(I p){for(I q:path){if(q>compatibility_limit)break;if((p+1)%q==0)return false;}return true;}
bool could_be_prime(I p){
 if(p<=sieve_limit)return std::binary_search(primes.begin(),primes.end(),p);
 Z n=p;return mpz_probab_prime_p(n.get_mpz_t(),32)!=0;
}
void last(const Z& h,const Z& sig){
 Z deficit=2*h-sig;
 Z bound=(sig-1)/deficit;
 if(bound<=path.back())return;
 assert(bound.fits_ulong_p());
 I q=bound.get_ui();if(q%2==0)--q;if(q<=path.back())return;
 // Collect a safe envelope, including even if its upper endpoint is composite.
 auto& v=groups[std::vector<I>(path.begin(),path.begin()+7)];
 ++v.count;
 for(unsigned i=7;i<=path.size();++i){
  I l=i==path.size()?path.back()+2:path[i];
  I u=i==path.size()?q:path[i];
  v.lo[i]=v.lo[i]?std::min(v.lo[i],l):l;v.hi[i]=std::max(v.hi[i],u);
 }
 ++terminal_count[path.size()];
 Z formal=sig-deficit*q;
 if(floor_bound==0||formal<floor_bound)floor_bound=formal;
 for(;q>path.back() && (best==0 || formal<best);q-=2,formal+=2*deficit){
  ++prime_checks;
  if(allowed(q)&&could_be_prime(q)){
   best=formal;best_path=path;best_path.push_back(q);break;
  }
 }
}
void recurse(std::size_t index,unsigned left,const Z& h,const Z& sig){
 // An abundant prefix has already been handled by the theorem at a lower rank.
 if(sig>=2*h){assert(sig>2*h);++pruned_abundant;return;}
 if(left==1){last(h,sig);return;}
 std::vector<unsigned> buf;
 auto next=[&](){while(index<primes.size() && !allowed(primes[index]))++index;assert(index<primes.size());return primes[index++];};
 Z lhs=sig,rhs=2*h;
 for(unsigned j=0;j<left;++j){auto x=next();buf.push_back(x);lhs*=x+1;rhs*=x;}
 for(size_t i=0;lhs>rhs;++i){
  I p=buf[i];auto ni=std::upper_bound(primes.begin(),primes.end(),p)-primes.begin();
  path.push_back(p);recurse(ni,left-1,h*p,sig*(p+1));path.pop_back();
  auto x=next();buf.push_back(x);lhs/=p+1;lhs*=x+1;rhs/=p;rhs*=x;
 }
}
int main(int argc,char** argv){
 assert(argc==2 || argc==3);if(argc==3)compatibility_limit=std::stoul(argv[2]);unsigned k=std::stoul(argv[1]);assert(k>=8&&k<=25);
 init();recurse(0,k,1,1);
 for(auto& item:groups){
  std::cout<<"STEM";for(I p:item.first)std::cout<<" "<<p;
  std::cout<<" count "<<item.second.count;
  for(unsigned i=7;i<k;++i) std::cout<<" "<<item.second.lo[i]<<":"<<item.second.hi[i];
  std::cout<<"\n";
 }
 std::cout<<"rank "<<k<<" terminal "<<terminal_count[k-1]<<" nondeficient "<<pruned_abundant<<" tested "<<prime_checks<<" formal_min "<<floor_bound<<" prime_min "<<best<<" at";
 for(auto p:best_path) std::cout<<" "<<p;
 std::cout<<"\n";
}
