// Thing 2: literal trial-division cross-check for every parameter pair.
#include <iostream>
#include <cstdlib>
#include <vector>
#include <cstdint>
int main(){
 using U=uint64_t;
 constexpr U limit=1500000;
 std::vector<unsigned char> composite(limit+1);
 std::vector<U> primes;
 for(U p=2;p<=limit;p++)if(!composite[p]){
  primes.push_back(p);
  if(p*p<=limit)for(U j=p*p;j<=limit;j+=p)composite[j]=true;
 }
 auto exact=[&](U n){
  if(n<2)return false;
  if(n<=limit)return !composite[n];
  if(n>limit*limit){std::cerr<<"candidate exceeds trial sieve\n";std::exit(1);}
  for(U p:primes){if(p*p>n)break;if(n%p==0)return false;}
  return true;
 };
 U lo,hi;
 while(std::cin>>lo>>hi){
  if(lo<1||hi>65535||lo>hi)return 1;
  U params=0,pairs=0;
  for(U p:primes){
   if(p<lo)continue;
   if(p>hi)break;
   for(U D=3;2*D*(D+1)<=p;D+=2){
    if(D*p%4!=3)continue;
    ++params;
    U q=D*p*p-(D+1)*p+1-D*D;
    pairs+=exact(q);
   }
  }
  std::cout<<lo<<" "<<hi<<" "<<params<<" "<<pairs<<"\n";
 }
 return !std::cin.eof();
}
