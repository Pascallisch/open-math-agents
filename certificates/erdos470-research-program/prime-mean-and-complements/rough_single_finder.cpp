#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using U=std::uint64_t;
using W=__uint128_t;
int main(int argc,char **argv) {
 if(argc<2||argc>3)return 2;
 bool canonical=argc==2||std::stoi(argv[2])!=0;
 int limit=std::stoi(argv[1]),width=262144;
 std::vector<int> primes;
 for(int p=3;static_cast<U>(p)*p<=static_cast<U>(limit);p+=2){
  bool ok=true;for(int q:primes){if(q*q>p)break;if(p%q==0){ok=false;break;}}if(ok)primes.push_back(p);
 }
 U deficient=0,lin=0,high=0,both=0,rows=0;
 for(int start=1;start<=limit;start+=2*width){
  int end=std::min(limit,start+2*width-2),n=(end-start)/2+1;
  std::vector<unsigned> rem(n),largest(n,1);std::vector<U> sums(n,1);
  for(int i=0;i<n;i++)rem[i]=start+2*i;
  for(int p:primes){
   if(U(p)*p>U(end))break;
   int v=(start+p-1)/p;if(v%2==0)++v;
   for(int c=v*p;c<=end;c+=2*p){
    int i=(c-start)/2;U g=1;
    do{rem[i]/=p;g=g*p+1;}while(rem[i]%p==0);
    largest[i]=p;sums[i]*=g;
   }
  }
  for(int i=0;i<n;i++){
   U h=start+2*i,s=sums[i],r=rem[i],P=largest[i];
   if(r>1){s*=1+r;P=r;}
   if(h==1||s>=2*h)continue;
   ++deficient;U d=2*h-s,q=s/d+1;
   if(q<3||(canonical&&q<=P))continue;
   U minimum=canonical?P:1;
   // Odd singleton q imposes the residue E=S-d modulo 2d. Its largest possible E occurs at q=E+1.
   U lo=(s-d)%(2*d),hi=(s-d)/(d+1);
   if(lo<minimum)lo+=((minimum-lo+2*d-1)/(2*d))*(2*d);
   bool linear=lo<=hi;
   // Nonlinear terminal: the first positive excess E_a=(k q^a-S)/(q-1), k=S%d.
   U k=s%d,exp=0,e=0;
   if(q%2 && k && s>=q){
    W z=k;while(z<=s){z*=q;++exp;}
    W t=(z-s)/(q-1);
    if(t>=minimum&&t<q&&exp>=2&&h%q!=0)e=U(t);
   }
   if(!linear&&!e)continue;
   if(linear)++lin;
   if(e)++high;
   if(linear&&e)++both;
   ++rows;
   std::cout<<h<<' '<<s<<' '<<P<<' '<<(linear?lo:0)<<' '<<(linear?hi:0)<<' '<<(e?q:0)<<' '<<(e?exp:0)<<' '<<e<<'\n';
  }
 }
 std::cerr<<"bound "<<limit<<" deficient "<<deficient<<" emitted "<<rows<<" linear "<<lin<<" nonlinear "<<high<<" overlap "<<both<<"\n";
}
