#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
int main(int argc,char** argv){
 unsigned cap=argc>1?std::strtoul(argv[1],nullptr,10):20000000;
 std::vector<unsigned> s(cap/2+1),lp(cap/2+1);
 for(unsigned d=1;d<cap;d+=2){
  if(d>1 && !lp[d/2])for(unsigned m=d;m<cap;m+=2*d) if(!lp[m/2]) lp[m/2]=d;
  for(unsigned m=d;m<cap;m+=2*d)s[m/2]+=d;
 }
 unsigned count=0, cases=0;
 for(unsigned n=3;n<cap;n+=2){
  if(s[n/2]<=2*n)continue;
  unsigned t=n; std::vector<unsigned> p;
  bool prim=true;
  while(t>1) {
   unsigned r=lp[t/2],v=0;
   if(s[n/r/2]>=2*(n/r)){prim=false;break;}
   do{t/=r;++v;}while(t%r==0);
   if(v==1)p.push_back(r);
  }
  if(!prim || p.size()<3)continue;
  ++count; unsigned E=s[n/2]-2*n;
  for(unsigned i=0;i<p.size();++i)for(unsigned j=i+1;j<p.size();++j)for(unsigned k=j+1;k<p.size();++k){
   unsigned a=p[i],b=p[j],c=p[k],K=n/(a*b*c);
   uint64_t mass=uint64_t(s[K/2])*(1+a+b+c);
   if(mass>=E)continue;
   ++cases;
   std::cout<<n<<' '<<E<<' '<<K<<' '<<a<<' '<<b<<' '<<c<<' '<<mass<<'\n';
  }
 }
 std::cerr<<"eligible primitive odd integers "<<count<<"; singleton mass failure tuples "<<cases<<'\n';
}
