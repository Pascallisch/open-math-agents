// Prospective E=6, 5-free m² p^a q r, p<q<r, odd a>=3.
// Exhaustive only when the final line says COMPLETE; all caps emit OPEN.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using U=uint64_t; using Z=mpz_class;
struct Stop{};
int main(int argc,char**argv){
 if(argc!=6){std::cerr<<"usage: smallest-powered m_min m_max prime_cap max_steps max_candidates\n";return 2;}
 U mlo=std::stoull(argv[1]),mhi=std::stoull(argv[2]),pcap=std::stoull(argv[3]),stepmax=std::stoull(argv[4]),candmax=std::stoull(argv[5]);
 if(mhi>100000000 || mlo>mhi || pcap<7 || pcap>20000000 || !stepmax || !candmax)throw std::runtime_error("invalid range/resource caps");
 std::vector<uint32_t> spf(mhi+1);for(U i=2;i*i<=mhi;++i)if(!spf[i])for(U j=i*i;j<=mhi;j+=i)if(!spf[j])spf[j]=i;
 std::vector<bool> comp(pcap+1);for(U i=2;i*i<=pcap;++i)if(!comp[i])for(U j=i*i;j<=pcap;j+=i)comp[j]=true;
 std::vector<U> primes;for(U p=3;p<=pcap;p+=2)if(!comp[p])primes.push_back(p);
 U steps=0,cores=0,bases=0,qs=0,powers=0,ints=0,probable=0,opens=0;bool truncated=false;U lastM=0;
 auto tick=[&](){if(steps>=stepmax)throw Stop{};++steps;};
 auto open=[&](const char*tag,U m,U p,const Z& bound){++opens;if(opens<=30)std::cout<<"OPEN "<<tag<<" m="<<m<<" p="<<p<<" upper="<<bound<<"\n";};
 auto coreSigma=[&](U m){Z S=1;U u=m;while(u>1){U p=spf[u]?spf[u]:u;unsigned e=0;do{u/=p;++e;}while(u%p==0);Z term=1,cur=1;for(unsigned j=0;j<2*e;++j){cur*=p;term+=cur;}S*=term;}return S;};
 auto emit=[&](U m,U p,U q,unsigned a,const Z&r){
  ++ints;int status=mpz_probab_prime_p(r.get_mpz_t(),40);bool fresh=(r>Z(m) || Z(m)%r!=0);
  bool plausible=(r>Z(q) && mpz_odd_p(r.get_mpz_t()) && fresh && status!=0);
  if(plausible){
   ++probable;
   if(status==1){++opens;std::cout<<"OPEN TERMINAL_PRIME_UNCERTIFIED m="<<m<<" p="<<p<<" a="<<a<<" q="<<q<<" r="<<r<<"\n";}
   if(status==2){Z X;mpz_ui_pow_ui(X.get_mpz_t(),p,a);Z S=coreSigma(m),G=(Z(p)*X-1)/(p-1);Z N=Z(m)*m*X*q*r;Z sig=S*G*(q+1)*(r+1);if(sig-2*N!=6)throw std::runtime_error("candidate equality mismatch");std::cout<<"CERTIFIED_HIT N="<<N<<"\n";}
  }
  std::cout<<"INTEGRAL m="<<m<<" p="<<p<<" a="<<a<<" q="<<q<<" r="<<r<<" fresh="<<fresh<<" ordered="<<(r>Z(q))<<" primality="<<(status==0?"COMPOSITE":status==2?"GMP_DEFINITE_PRIME":"PROBABLE_UNCERTIFIED")<<"\n";
  if(ints>=candmax){std::cout<<"OPEN CANDIDATE_OUTPUT_LIMIT\n";throw Stop{};}
 };
 try{
 for(U m=(mlo|1ULL);m<=mhi;m+=2){
  lastM=m;tick();if(m%5==0)continue;
  Z M=Z(m)*m,S=coreSigma(m),d=2*M-S;if(d<=0)continue;
  Z g;mpz_gcd(g.get_mpz_t(),M.get_mpz_t(),S.get_mpz_t());if(Z(6)%g!=0)continue;++cores;
  auto possible=[&](const Z&p){return S*p*(p+3)*(p+5)>2*M*(p-1)*(p+2)*(p+4);};
  Z lo=2,hi=4;while(possible(hi))hi*=2;
  while(hi-lo>1){Z mid=(lo+hi)/2;if(possible(mid))lo=mid;else hi=mid;}
  if(lo>Z(pcap))open("P_TABLE",m,0,lo);
  for(U p:primes){if(Z(p)>lo)break;tick();if(p==5 || m%p==0)continue;
   if(p>3 && mpz_divisible_ui_p(S.get_mpz_t(),p))continue;
   Z A=d*p-2*M;if(A==0){std::cout<<"OPEN UNEXPECTED_ZERO_A m="<<m<<" p="<<p<<"\n";++opens;continue;}++bases;
   if(A<0){
    Z X=Z(p)*p*p;
    for(unsigned a=3;(-A)*X<S;a+=2,X*=Z(p)*p){
     tick();++powers;Z S1=S*(p*X-1)/(p-1),D1=(A*X+S)/(p-1);
     if(D1<=0 || (S*(p*X-1))%(p-1)!=0 || (A*X+S)%(p-1)!=0){std::cout<<"OPEN INTERNAL_IDENTITY\n";++opens;continue;}
     Z qmax=(2*S1-1)/D1;if(qmax>Z(pcap))open("Q_TABLE_NEG",m,p,qmax);
     for(U q:primes){if(q<=p)continue;if(Z(q)>qmax)break;tick();++qs;if(q==5||m%q==0||mpz_divisible_ui_p(S1.get_mpz_t(),q))continue;
      Z den=D1*q-S1,num=S1*(q+1)-6;if(den<=0||num<=0||num%den!=0)continue;Z r=num/den;emit(m,p,q,a,r);
     }
    }
   }else{
    Z qmax=(2*S*p-1)/A;if(qmax>Z(pcap))open("Q_TABLE_POS",m,p,qmax);
    for(U q:primes){if(q<=p)continue;if(Z(q)>qmax)break;tick();++qs;if(q==5||m%q==0||mpz_divisible_ui_p(S.get_mpz_t(),q))continue;
     Z C=S*(q+1),F=6*(Z(p)-1),H=S*p-A*q;if(H==0)continue;
     Z X=Z(p)*p*p,limit;
     if(H>0)limit=(C-1)/H;
     else {Z J=-H,rmax=(p*C-1)/J;limit=C*(rmax+1)+F;}
     for(unsigned a=3;X<=limit;a+=2,X*=Z(p)*p){
      tick();++powers;Z den=C-H*X,num=p*C*X-C-F;
      if(den<=0||num<=0)continue;
      if(num%den!=0)continue;Z r=num/den;emit(m,p,q,a,r);
     }
    }
   }
  }
  if(mhi-m<2)break;
 }
 }catch(const Stop&){truncated=true;std::cout<<"OPEN RESOURCE_LIMIT last_m="<<lastM<<"\n";}
 std::cout<<"SUMMARY cores="<<cores<<" bases="<<bases<<" qtests="<<qs<<" powers="<<powers<<" integrals="<<ints<<" probable="<<probable<<" steps="<<steps<<" last_m="<<lastM<<" opens="<<opens<<" status="<<((opens||truncated)?"OPEN":"COMPLETE")<<"\n";
 return (opens||truncated)?2:0;
}
