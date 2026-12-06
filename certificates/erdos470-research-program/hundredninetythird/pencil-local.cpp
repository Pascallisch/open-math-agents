#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using Poly=vector<int>;
int p; constexpr int e=312;
int mod(int x) {auto r=x%p;return r<0?r+p:r;}
int pw(int a,int n){int b=1;while(n){if(n&1)b=b*a%p;a=a*a%p;n>>=1;}return b;}
void trim(Poly& x){while(!x.empty()&&!x.back())x.pop_back();}
Poly scale(Poly a,int q){for(auto& e:a)e=e*q%p;trim(a);return a;}
Poly add(Poly a,const Poly& b,int sign=1){a.resize(max(a.size(),b.size()));for(size_t i=0;i<b.size();++i)a[i]=mod(a[i]+sign*b[i]);trim(a);return a;}
Poly mul(const Poly& a,const Poly& b){if(a.empty()||b.empty())return {};Poly c(a.size()+b.size()-1);for(size_t i=0;i<a.size();++i)if(a[i])for(size_t j=0;j<b.size();++j)c[i+j]=(c[i+j]+a[i]*b[j])%p;trim(c);return c;}
pair<Poly,Poly> divrem(Poly a,const Poly& b){if(b.empty())throw runtime_error("zero divisor");
 if(a.size()<b.size())return {{},a};
 Poly q(a.size()-b.size()+1);int v=pw(b.back(),p-2);
 while(a.size()>=b.size()){size_t k=a.size()-b.size();int h=a.back()*v%p;q[k]=h;
 for(size_t j=0;j<b.size();++j)a[k+j]=mod(a[k+j]-h*b[j]);
 trim(a);}
 trim(q);return {q,a};}
Poly sw(Poly Z){Poly F{1};for(int i=0;i<e;i++)F=add(mul(F,Z),{1});return F;}
int ev(const Poly& a,int z){int v=0;for(auto i=a.rbegin();i!=a.rend();++i)v=(v*z+*i)%p;return v;}
int deg(const Poly& a){return (int)a.size()-1;}
Poly der(const Poly& a){Poly b;for(size_t i=1;i<a.size();++i)b.push_back(((i%p)*a[i])%p);trim(b);return b;}
Poly gd(Poly a,Poly b){while(!b.empty()){Poly r=divrem(a,b).second;a=move(b);b=move(r);}return a;}
int odd_kernel_degree(Poly f){
 if(deg(f)<1)return 0;
 Poly c=gd(f,der(f)), w=divrem(f,c).first;
 int out=0;
 for(int i=1;deg(w)>0;++i){
  Poly y=gd(w,c);
  auto [z,rem1]=divrem(w,y);auto [q,rem2]=divrem(c,y);
  if(!rem1.empty()||!rem2.empty())throw runtime_error("bad sqf decomposition");
  if(i%2)out+=deg(z);
  w=move(y);c=move(q);
 }
 if(deg(c)>0){
  Poly r(deg(c)/p+1);
  for(int i=0;i<=deg(c);++i) {
   if(i%p){if(c[i])throw runtime_error("bad inseparable remainder");}
   else r[i/p]=c[i];
  }
  out+=odd_kernel_degree(r);
 }
 return out;
}
int main(int argc,char**argv){
 if(argc!=2)return 1;p=atoi(argv[1]);if(p<3 || (312%(p-1)))return 2;
 for(int d=2;d*d<=p;++d)if(!(p%d))return 2;
 long long cases=0,bad=0;int minSimple=624,minCertified=624;
 const int B=9%p*(313%p)*pw(17047%p,4)%p*pw(2159636974787LL%p,2)%p;
 for(int a=1;a<p;++a)for(int t=0;t<p;++t){
  Poly F=mul(sw({0,1}),sw({t,a})), L{1};for(int i=0;i<e;++i)L=mul(L,{0,t,a});
  if(deg(F)!=2*e||deg(L)!=2*e)throw runtime_error("degree");
  Poly A=F,C=L,U{},V{1};
  while(!C.empty()){auto [Q,R]=divrem(A,C);A=move(C);C=move(R);Poly T=add(U,mul(Q,V),-1);U=move(V);V=move(T);}
  if(deg(A)!=0)throw runtime_error("nonconstant gcd");
  Poly T=divrem(scale(U,pw(A[0],p-2)),F).second;
  if(divrem(add(mul(L,T),{p-1}),F).second.size())throw runtime_error("inverse");
  for(int x=1;x<p;++x)if((a*x+t)%p){
    int fv=ev(F,x);if(!fv)throw runtime_error("F value zero");
    int lam=mod(B-4*ev(T,x))*pw(fv,p-2)%p;
    Poly H=add(scale(T,4%p),scale(F,lam));
    const int degree=deg(H), g=deg(gd(H,der(H))), simple=degree-2*g;
    if(ev(H,x)!=B)throw runtime_error("residue at x differs");
    int certificate=simple>=3?simple:odd_kernel_degree(H);
    cout<<p<<" "<<a<<" "<<t<<" "<<x<<" "<<lam<<" "<<degree<<" "<<g<<" "<<simple<<" "<<certificate<<"\n";
    ++cases;minSimple=min(minSimple,simple);minCertified=min(minCertified,certificate);if(certificate<3)++bad;
  }
 }
 cerr<<p<<" prime: "<<cases<<" cases, minimum simple-root lower bound "<<minSimple<<", minimum certified odd kernel "<<minCertified<<", bad "<<bad<<"\n";
 return 0;
}
