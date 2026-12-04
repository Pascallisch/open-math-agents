// Include every integer in each printed terminal interval without primality pruning.
#include <gmpxx.h>
#include <cassert>
#include <iostream>
#include <string>
using Z=mpz_class;
int main(){
 std::string tag; unsigned rows=0; unsigned long total=0;
 while(std::cin>>tag && tag=="LARGE"){
  Z h,s;unsigned long prev,lo,hi;
  std::cin>>h>>s>>prev>>lo>>hi;
  Z d=2*h-s, den=d*lo-s, num=s*(lo+1)-2;
  assert(den>0 && lo>prev);
  unsigned long solutions=0;
  for(unsigned long p=lo;p<=hi;++p,num+=s,den+=d){
   ++total;
   if(!mpz_divisible_p(num.get_mpz_t(),den.get_mpz_t()))continue;
   Z q=num/den;
   if(q>p && p%2 && mpz_odd_p(q.get_mpz_t())){
    std::cout<<"INTEGRAL_PAIR "<<h<<" "<<p<<" "<<q<<"\n";++solutions;
   }
  }
  std::cout<<"range "<<lo<<" "<<hi<<" integral_odd_pairs "<<solutions<<"\n";++rows;
 }
 std::cout<<"prefixes "<<rows<<" integers_tested "<<total<<"\n";
}
