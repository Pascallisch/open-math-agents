// Count exact outer slots for E=6 with two odd heights >=3. No inner equation tests.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <iterator>
#include <vector>
using U=uint64_t;using W=__uint128_t;
void wout(W x){if(x>=10)wout(x/10);std::cout<<char('0'+x%10);}
U rt(W x){
  U t=(U)std::sqrt((long double)x);
  while(W(t)*t>x)--t;
  while(t<UINT64_MAX&&W(t+1)*(t+1)<=x)++t;
  return t;
}
U cr(W x){U t=rt(x);return t+(W(t)*t<x);}
int main(int argc,char**argv){
 U top=argc>1?std::stoull(argv[1]):100000000ULL;
 if(top>100000000ULL)return 2;
 U PT=top<30000000?20000000:200000000;
 std::vector<bool> comp(PT/2+1);
 for(U p=3;p*p<=PT;p+=2)if(!comp[p/2])for(U q=p*p;q<=PT;q+=2*p)comp[q/2]=true;
 std::vector<uint32_t> primes;
 for(U q=3;q<=PT;q+=2)if(!comp[q/2])primes.push_back(q);
 std::vector<uint16_t> least(top/2+1);
 for(U p=3;p*p<=top;p+=2)if(!least[p/2])for(U q=p*p;q<=top;q+=2*p)if(!least[q/2])least[q/2]=p;
 U n=0,pc=0,nA=0,aL=0,nAL=0,an=0,pl=0,ph=0,pa=0,maxNA=0,overP=0,overL=0,overH=0;
 W maxQ=0,wideHigh=0;
 auto slots=[&](U lo,W hi)->U{
   if(hi<lo)return 0;
   if(hi>PT)return 0;
   return std::upper_bound(primes.begin(),primes.end(),U(hi))-std::lower_bound(primes.begin(),primes.end(),lo);
 };
 for(U m=1;m<=top;m+=2){
   U s=1,x=m,m2=m*m;
   while(x>1){
     U p=least[x/2]?least[x/2]:x,pp=1;
     do{x/=p;pp*=p*p;}while(x%p==0);
     s*= (W(pp)*p-1)/(p-1);
   }
   if(s>=2*m2)continue;
   ++n;U d=2*m2-s,pcap=(4*m2-1)/d;
   auto ok=[&](U p){return W(s)*p*p>W(2)*m2*(p-1)*(p-1);};
   if(pcap>PT&&ok(PT+1)){++overP;std::cout<<"OPEN P "<<m<<"\n";}
   for(U p:primes){
     if(p>pcap || !ok(p))break;
     if(m%p==0)continue;
     ++pc;
     W dp=W(d)*p;
     if(dp<2*m2){
       ++nA;
       U a=2*m2-U(dp),capP=(s-1)/a;
       W p3=W(p)*p*p,p2=W(p)*p;
       for(W P=p3;P<=capP;){
         ++aL;W MM=W(m2)*P,SS=W(s)*(p*P-1)/(p-1),D=2*MM-SS;
         W capQ=std::min((2*MM-1)/D,W(rt(D+5)));
         if(capQ>PT){
           ++nAL;maxNA=std::max(maxNA,U(capQ));
           std::cout<<"OPEN A "<<m<<" "<<p<<" ";wout(P);std::cout<<" ";wout(capQ);std::cout<<"\n";
         }else an+=slots(p+2,capQ);
         if(P>capP/p2)break;P*=p2;
       }
     }else{
       if(dp==2*m2)return 4;
       U A=U(dp-2*m2); W C=W(2)*m2*(p-1),Q=(C-1)/A;
       if(Q<p+2)continue;
       maxQ=std::max(maxQ,Q);
       W wire=W(16)*A*s, den=C*(p-1),width=(wire+den-1)/den;
       W small=std::max<W>(cr(2*W(A)),cr((2*W(s)+12*W(p-1)+p-2)/(p-1)));
       W low=std::min(Q,std::max(small,width)-1);
       if(low>=p+2&&low>PT){++overL;std::cout<<"OPEN L "<<m<<" "<<p<<" ";wout(low);std::cout<<"\n";}
       else pl+=slots(p+2,low);
       W lower=std::max<W>(p+2,low+1);
       if(Q>=width)lower=std::max(lower,Q-width+1);
       if(lower>Q)continue;
       if(Q<=PT)ph+=slots(U(lower),Q);
       else {++overH; wideHigh+=Q-lower+1;}
     }
   }
 }
 std::cout<<"CORES "<<n<<" p "<<pc<<"; A-negative "<<nA<<" prefix powers "<<aL<<" qslots "<<an<<" wide "<<nAL<<" max "<<maxNA<<"\n";
 std::cout<<"A-positive low slots "<<pl<<" high prime slots "<<ph<<" wide high integer slots ";
 wout(wideHigh);std::cout<<" intervals "<<overH<<" max theoretical q ";wout(maxQ);
 std::cout<<"; open "<<overP<<" "<<overL<<"\n";
}
