// Reverse batch check: search the true third-prime window against the product
// of all possible R records and retain only shared primes. No full interval
// primorial is ever stored. GMP and a 64-bit unsigned long are required.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <vector>
using Big=mpz_class;using Word=unsigned long;
constexpr Word M=815634435,lower=2*M-8,upper=3*M;
template<class F> Big balanced(size_t l,size_t r,F val) {
 if(r-l<=24){Big out=1;for(size_t i=l;i<r;i++)out*=val(i);return out;}
 size_t k=(l+r)/2;return balanced(l,k,val)*balanced(k,r,val);
}
Big gcd_big(const Big&a,const Big&b){Big g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
int main(int argc,char**argv){
 assert(argc==3);std::ifstream in(argv[1],std::ios::binary);std::ofstream out(argv[2]);assert(in&&out);
 std::vector<Big> candidates; std::array<unsigned char,16> word{};
 while(in.read((char*)word.data(),16)){Big x;mpz_import(x.get_mpz_t(),16,-1,1,0,0,word.data());assert(x>1);candidates.push_back(std::move(x));}
 assert(in.eof() && in.gcount()==0 && !candidates.empty());
 Big all=balanced(0,candidates.size(),[&](size_t i)->const Big&{return candidates[i];});
 std::cerr<<"candidate records "<<candidates.size()<<" product bits "<<mpz_sizeinbase(all.get_mpz_t(),2)<<std::endl;
 std::vector<Word> base,shared;
 for(Word p=3;p*p<=upper;p+=2){bool ok=true;for(Word q:base){if(q*q>p)break;if(p%q==0){ok=false;break;}}if(ok)base.push_back(p);}
 const Word size=1UL<<22,group=512;
 Word primecount=0;
 for(Word lo=lower+1;lo<=upper;lo+=2*size){
  Word hi=std::min(upper,lo+2*size-2);std::vector<char> flags((hi-lo)/2+1,1);std::vector<Word> primes;
  for(Word p:base){Word first=lo+(p-lo%p)%p;if(first%2==0)first+=p;for(Word n=first;n<=hi;n+=2*p)flags[(n-lo)/2]=0;}
  for(size_t i=0;i<flags.size();i++)if(flags[i])primes.push_back(lo+2*i);
  primecount+=primes.size();std::vector<Big> groups;
  for(size_t i=0;i<primes.size();i+=group)groups.push_back(balanced(i,std::min(primes.size(),i+group),[&](size_t j){return primes[j];}));
  std::vector<std::vector<Big>> tree;
  tree.push_back(std::move(groups));
  while(tree.back().size()>1){
   const auto &prev=tree.back();std::vector<Big> next((prev.size()+1)/2);
   for(size_t j=0;j<next.size();j++){next[j]=prev[2*j];if(2*j+1<prev.size())next[j]*=prev[2*j+1];}
   tree.push_back(std::move(next));
  }
  tree.back()[0]=all%tree.back()[0];
  for(size_t level=tree.size()-1;level>1;level--){
   auto& up=tree[level];auto& down=tree[level-1];
   for(size_t j=0;j<down.size();j++) down[j]=up[j/2]%down[j];
  }
  for(size_t i=0;i<tree[0].size();i++){
   Big part=gcd_big(tree[1][i/2],tree[0][i]);if(part==1)continue;
   Word end=std::min(primes.size(),(i+1)*group);
   for(size_t j=i*group;j<end && part>1;j++){
    Word p=primes[j];if(mpz_divisible_ui_p(part.get_mpz_t(),p)){shared.push_back(p);mpz_divexact_ui(part.get_mpz_t(),part.get_mpz_t(),p);}
   }
   assert(part==1);
  }
  if((lo-(lower+1))/(2*size)%8==0)std::cerr<<"upper "<<hi<<" shared "<<shared.size()<<std::endl;
 }
 Big pool=balanced(0,shared.size(),[&](size_t i){return shared[i];});
 Word records=0;
 for(size_t l=0;l<candidates.size();l+=group){
  size_t r=std::min(l+group,candidates.size());
  Big block=balanced(l,r,[&](size_t i)->const Big&{return candidates[i];});
  Big remainder=pool%block;
  for(size_t i=l;i<r;i++){
   Big g=gcd_big(remainder,candidates[i]);if(g>1){++records;out<<candidates[i]<<' '<<g<<'\n';}
  }
 }
 std::cout<<"examined "<<candidates.size()<<" prime window "<<primecount<<" distinct matching primes "<<shared.size()<<" matched records "<<records<<std::endl;
}
