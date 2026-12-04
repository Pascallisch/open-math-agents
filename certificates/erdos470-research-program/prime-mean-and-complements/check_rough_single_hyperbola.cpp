#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using U=std::uint64_t;
using I=__int128_t;
int main(int argc,char**argv){
 if(argc!=2)return 2;
 int bound=std::stoi(argv[1]);const int width=262144;
 U deficit=0,rows=0,count=0,higher=0,maxq=0;
 for(int lo=1;lo<=bound;lo+=2*width){
  int hi=std::min(bound,lo+2*width-2),size=(hi-lo)/2+1;
  std::vector<unsigned> S(size,0);
  for(int d=1;U(d)*d<=U(hi);d+=2){
   int b=std::max(d,(lo+d-1)/d);if(b%2==0)++b;
   int j=(b*d-lo)/2;
   for(int e=b;j<size;e+=2,j+=d)S[j]+=d+e;
   if(b==d)S[(d*d-lo)/2]-=d;
  }
  for(int i=0;i<size;i++){
   U h=lo+2*i,s=S[i];if(h==1||s>=2*h)continue;
   ++deficit;U d=2*h-s,low=std::max<U>(3,(s/(d+1)+1)|1),high=(s-1)/d;
   if(!(high%2))--high; // high ≥1 for every composite and prime h>1
   U q=s/d+1,he=0,hv=0;
   if(q>=3&&q%2&&h%q&&q*s>2*h*(q-1)){
    // Compare the exact excess at successive powers, not Euclidean remainders.
    I E=-I(d);U a=0;
    while(E<=0){E=E*q+s;++a;}
    if(a>=2&&E<I(q)){he=a;hv=U(E);++higher;}
   }
   if(low<=high||he){
    ++rows;if(low<=high){count+=(high-low)/2+1;maxq=std::max(maxq,high);}
    std::cout<<h<<' '<<s<<' '<<(low<=high?low:0)<<' '<<(low<=high?high:0)<<' '<<(he?q:0)<<' '<<he<<' '<<hv<<'\n';
   }
  }
 }
 std::cerr<<"deficient "<<deficit<<" rows "<<rows<<" parameters "<<count<<" nonlinear "<<higher<<" highest "<<maxq<<"\n";
}
