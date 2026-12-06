// Exact two odd powered primes of heights >=3, plus an odd square core.
// No last-prime or height cutoff. Numbers above the sieve table remain candidates.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <gmpxx.h>
#include <vector>
using U=uint64_t;using W=__uint128_t;using Z=mpz_class;
constexpr W MAXW=~W(0);
Z nz(W x){return (Z(U(x>>64))<<64)+U(x);}
W wz(const Z& z){return (W(Z(z>>64).get_ui())<<64)|z.get_ui();}
void emit(W x){if(x>=10)emit(x/10);std::cout<<char('0'+x%10);}
struct Count{U cores=0,p=0,neg=0,positive=0,pre=0,preWide=0,end=0,ea=0,ee=0,candidates=0,open=0;};
struct Runner {
 const U pt;
 const std::vector<bool>&mask;
 Count n;
 bool eligible(W q,U m,U p)const{return q>p&&q%2&&m%q&&(q>pt||!mask[U(q)/2]);}
 bool eligible(const Z& q,U m,U p)const{return q>p&&mpz_odd_p(q.get_mpz_t())&&Z(m)%q!=0&&(q>pt||!mask[q.get_ui()/2]);}
 void emitPrefix(U m,U p,unsigned a,W q,unsigned b){
   ++n.candidates;std::cout<<"P "<<m<<" "<<p<<" "<<a<<" ";emit(q);std::cout<<" "<<b<<"\n";
 }
 void emitPrefix(U m,U p,unsigned a,const Z& q,unsigned b){
   ++n.candidates;std::cout<<"P "<<m<<" "<<p<<" "<<a<<" "<<q<<" "<<b<<"\n";
 }
 // Unique-last-prime testing with a geometric sum represented by all-one base-q digits.
 void prefix(U m,U p,unsigned a,W M,W S,W excl){
   ++n.pre;
   if(S>=2*M)return;
   W d=2*M-S,q=(2*M)/d,j=(2*M)%d;
   if(!j || (excl&&q>=excl) || !eligible(q,m,p) || (d+6)/q<q || (d+6)%j)return;
   W sum=(d+6)/j;unsigned b=0;
   while(sum&&sum%q==1){sum/=q;++b;}
   if(!sum&&b>=3&&b%2)emitPrefix(m,p,a,q,b);
 }
 void prefix(U m,U p,unsigned a,const Z& M,const Z& S,W excl){
   ++n.pre;++n.preWide;
   Z d=2*M-S;if(d<=0)return;
   Z q=(2*M)/d,j=(2*M)%d;
   if(j==0 || (excl&&q>=nz(excl)) || !eligible(q,m,p) || (d+6)/q<q || (d+6)%j!=0)return;
   Z sum=(d+6)/j;unsigned b=0;
   while(sum>0&&sum%q==1){sum/=q;++b;}
   if(sum==0&&b>=3&&b%2)emitPrefix(m,p,a,q,b);
 }
 void geometric(U m,U p,U s,W cap,W excl,const Z* wideCap=nullptr){
   W P=W(p)*p*p,p2=W(p)*p,m2=W(m)*m;unsigned a=3;
   if(!wideCap){
      while(P<=cap){
        if(P>MAXW/(2*m2) || P>MAXW/p || (p*P-1)>MAXW/s)break;
        W S=W(s)*(p*P-1)/(p-1);
        prefix(m,p,a,m2*P,S,excl);
        if(P>cap/p2)return;
        P*=p2;a+=2;
      }
      if(P>cap)return;
   }
   Z Pz=nz(P),p2z=nz(p2),capz=wideCap?*wideCap:nz(cap),m2z=nz(m2);
   for(;Pz<=capz;Pz*=p2z,a+=2){
      Z S=Z(s)*(p*Pz-1)/(p-1),M=m2z*Pz;
      prefix(m,p,a,M,S,excl);
   }
 }
 void endpoint(U m,U p,W q,U s,W B){
   if(!eligible(q,m,p))return;
   ++n.end;
   Z P=p,Q=nz(q),b=nz(B),SS=s;
   Z R=(P-1)*(Q-1)*(Z(2)*m*m*SS+6*b);
   Z sp=SS*P,sq=SS*Q;
   for(int orient=0;orient<2;++orient){
     const Z& base=orient?Q:P;
     const Z& other=orient?P:Q;
     const Z& shift=orient?sp:sq;
     const Z& target=orient?sq:sp;
     Z power=base*base*base,rstep=base*base;
     unsigned a=3;
     for(;;power*=rstep,a+=2){
       Z f=b*power-shift;
       if(f<=0)continue;
       if(R/f<f)break;
       ++n.ea;
       if(R%f!=0)continue;
       Z g=R/f,otherPower=g+target;
       if(otherPower%b!=0)continue;
       ++n.ee;
       otherPower/=b;unsigned e=0;
       while(otherPower%other==0){otherPower/=other;++e;}
       if(otherPower==1&&e>=3&&e%2){
         ++n.candidates;std::cout<<"T "<<m<<" "<<p<<" "<<(orient?e:a)<<" "<<Q<<" "<<(orient?a:e)<<"\n";
       }
     }
   }
 }
};
int main(int argc,char**argv){
 U lim=argc>1?std::stoull(argv[1]):100000000ULL;
 if(lim>100000000ULL)return 2;
 U pt=lim<30000000?20000000:200000000;
 std::vector<bool> mask(pt/2+1);
 for(U p=3;p*p<=pt;p+=2)if(!mask[p/2])
  for(U n=p*p;n<=pt;n+=2*p)mask[n/2]=true;
 std::vector<uint32_t> primes;
 for(U p=3;p<=pt;p+=2)if(!mask[p/2])primes.push_back(p);
 std::vector<uint16_t> least(lim/2+1);
 for(U p=3;p*p<=lim;p+=2)if(!least[p/2])
  for(U n=p*p;n<=lim;n+=2*p)if(!least[n/2])least[n/2]=p;
 Runner r{pt,mask};
 for(U m=1;m<=lim;m+=2){
   U m2=m*m,s=1,x=m;
   while(x>1){
     U p=least[x/2]?least[x/2]:x,pow=1;
     do{x/=p;pow*=p*p;}while(x%p==0);
     s*= (W(pow)*p-1)/(p-1);
   }
   if(s>=2*m2)continue;
   ++r.n.cores;
   U d=2*m2-s;
   auto ok=[&](U p){return W(s)*p*p>W(2)*m2*(p-1)*(p-1);};
   if(ok(pt+1)){++r.n.open;std::cout<<"OPEN "<<m<<"\n";}
   for(U p:primes){
     if(!ok(p))break;
     if(m%p==0)continue;
     ++r.n.p;
     W dp=W(d)*p;
     if(dp<2*m2){
       ++r.n.neg;
       r.geometric(m,p,s,(s-1)/(2*m2-dp),0);
     }else{
       if(dp==2*m2)std::abort();
       ++r.n.positive;
       W A=dp-2*m2,C=W(2)*m2*(p-1),Q=(C-1)/A;
       if(Q<=p)continue;
       W B=C-A*Q, extra=6*(p-1);
       if(Q>p+1){
         if(Q<=(MAXW-extra)/s){
           W cap=(W(s)*Q+extra)/(A+B);
           r.geometric(m,p,s,cap,Q);
         }else{
           Z cap=(Z(s)*nz(Q)+nz(extra))/nz(A+B);
           r.geometric(m,p,s,0,Q,&cap);
         }
       }
       r.endpoint(m,p,Q,s,B);
     }
   }
 }
 auto n=r.n;
 std::cout<<"COUNTS "<<lim<<" "<<n.cores<<" "<<n.p<<" "<<n.neg<<" "<<n.positive
          <<"; prefix "<<n.pre<<" wide "<<n.preWide<<"; endpoint "<<n.end
          <<" geometric "<<n.ea<<" divides "<<n.ee<<"; candidates "<<n.candidates<<" open "<<n.open<<"\n";
}
