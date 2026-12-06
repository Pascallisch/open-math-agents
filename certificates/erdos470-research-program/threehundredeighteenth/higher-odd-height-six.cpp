// Complete continuation of C44 to E=6 and every odd powered height b>=5.
// Same audited X split and exact core sieve; no artificial cap on q or b.
#include <algorithm>
#include <gmpxx.h>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
using U=uint64_t;
using W=__uint128_t;
using Z=mpz_class;
constexpr U ORD=20000000, PT=200000000;
void emit(W a){if(a>=10)emit(a/10);std::cout<<char('0'+a%10);}
Z toZ(W t){return (Z(U(t>>64))<<64)+U(t);}
W fromZ(const Z& t){return (W(Z(t>>64).get_ui())<<64)|t.get_ui();}
U cb(W a){
 U x=(U)std::cbrt((long double)a);
 while(W(x)*x*x>a)--x;
 while(W(x+1)*(x+1)*(x+1)<=a)++x;
 return x;
}
int main(int argc,char**argv){
 U limit=argc>1?std::stoull(argv[1]):100000000ULL;
 if(limit>100000000ULL)return 2;
 U cap=limit<50000000?ORD:PT;
 std::vector<bool> composite(cap/2+1);
 for(U p=3;p*p<=cap;p+=2)if(!composite[p/2])
   for(U a=p*p;a<=cap;a+=2*p)composite[a/2]=true;
 std::vector<uint32_t> primes;
 for(U p=3;p<=cap;p+=2)if(!composite[p/2])primes.push_back(p);
 std::vector<uint16_t> least(limit/2+1);
 for(U p=3;p*p<=limit;p+=2)if(!least[p/2])
   for(U a=p*p;a<=limit;a+=2*p)if(!least[a/2])least[a/2]=p;
 U tested=0,aa=0,bb=0,raa=0,rbb=0,rare=0,pairs=0,open=0,ga=0,gb=0,gmp=0;
 for(U m=1;m<=limit;m+=2){
   U x=m,s=1;
   while(x>1){
     U p=least[x/2]?least[x/2]:x, pp=1;
     do {x/=p; pp*=p*p;}while(x%p==0);
     s*=(W(pp)*p-1)/(p-1);
   }
   U m2=m*m;
   if(s>=2*m2)continue;
   ++tested;
   U d=2*m2-s;
   W d2=W(d)*d;
   U X=std::max({U(3),(2*s+d-1)/d,cb((W(4)*m2*s+d2-1)/d2)+1});
   if(X>cap){++open;std::cout<<"OPENX "<<m<<" "<<X<<"\n";continue;}
   W x2=W(X)*X;
   W a0=W(4)*m2*s, xt=x2+X+1, bot=W(d)*X*(x2-X-1);
   W km=(a0>(~W(0))/xt?fromZ(Z(toZ(a0)*toZ(xt)/toZ(bot))):a0*xt/bot)+1;
   W pmax=(s+km)/d+1;
   if(pmax>cap){++open;std::cout<<"OPENP "<<m<<"\n";continue;}
   auto qa=std::upper_bound(primes.begin(),primes.end(),X);
   auto pb=std::upper_bound(primes.begin(),primes.end(),U(pmax));
   bool wide=X>ORD||pmax>ORD;
   if(wide){
     ++rare; raa+=qa-primes.begin(); rbb+=pb-primes.begin();
     std::cout<<"WIDE "<<m<<" "<<X<<" "<<U(pmax)<<"\n";
   }else{aa+=qa-primes.begin();bb+=pb-primes.begin();}
   for(auto it=primes.begin();it!=qa;++it){
     U q=*it;if(m%q==0)continue;
     W a=W(d)*(q-1), sq=W(s)*q, extra=W(6)*(q-1), c=W(s)+extra;
     if(a==s)std::abort();
     bool pos=a>s;
     W A=pos?a-s:s-a, qp=W(q)*q, z3=qp*q, maxw=~W(0);
     W pmax=pos?(sq-1)/A:0;
     // If q^5 does not fit W and A is negative, its cap (s-1)/(-A) is below 2^64.
     if(z3>maxw/qp&&!pos)continue;
     bool useg=z3>maxw/qp||(pos&&pmax+1>(maxw-extra)/s);
     unsigned h=5;
     if(!useg){
       W top=pos?W(s)*(pmax+1)+extra:W(s-1)/A;
       for(W z=z3*qp;z<=top;){
         if(z>(maxw-c)/sq || (pos&&A>(maxw-s)/z)){
           // Replay this q via GMP (the already examined heights cannot produce a missed case).
           useg=true;break;
         }
         W den=pos?A*z+s:s-A*z, num=sq*z-c;
         if(!den)std::abort();
         ++ga;
         if(num%den==0){
           W p=num/den;
           if(p>=3&&p!=q&&p%2&&m%p&&(p>cap||!composite[U(p)/2])){
             ++pairs;std::cout<<"A "<<m<<" ";emit(p);std::cout<<" "<<q<<" "<<h<<"\n";
           }
         }
         if(z>top/qp)break;
         z*=qp;h+=2;
       }
     }
     if(useg){
       ++gmp;
       Z top;
       if(pos)top=Z(s)*(toZ(pmax)+1)+toZ(extra);
       else top=toZ(W(s-1)/A);
       Z z;mpz_ui_pow_ui(z.get_mpz_t(),q,h);
       const Z aq=toZ(A), SQ=toZ(sq), C=toZ(c), step=toZ(qp);
       for(;z<=top;z*=step,h+=2){
         Z num=SQ*z-C,den;
         if(pos)den=aq*z+s;
         else den=Z(s)-aq*z;
         if(den<=0)std::abort();
         ++ga;
         if(num%den!=0)continue;
         Z p=num/den;
         if(p<3||p==q||p%2==0||Z(m)%p==0||(p<=cap&&composite[p.get_ui()/2]))continue;
         ++pairs;std::cout<<"G "<<m<<" "<<p<<" "<<q<<" "<<h<<"\n";
       }
     }
   }
   for(auto it=primes.begin();it!=pb;++it){
     U p=*it;if(m%p==0)continue;
     W z=W(d)*p;
     if(z<=s)continue;
     W l=z-s;
     if(l>=km)break;
     W w=W(p+1)*s, q=w/l+1, delta=w%l;
     if(q<=X||q==p||q%2==0||m%q==0||delta==0||(l+6)/q<q)continue;
     if((l+6)%delta)continue;
     W P=(l+6)/delta, q2=q*q;
     if(P/q2<q2)continue; // P>=q^4 required at any b>=5.
     W power=(q-1)*P+1; unsigned h=0; ++gb;
     while(power%q==0){power/=q;++h;}
     if(power!=1||h<5||h%2==0)continue;
     if(q<=cap&&composite[U(q)/2])continue;
     ++pairs;std::cout<<"B "<<m<<" "<<p<<" ";emit(q);std::cout<<" "<<h<<"\n";
   }
 }
 std::cout<<"COUNTS "<<limit<<" "<<tested<<" "<<aa<<" "<<bb<<" "<<rare<<" "<<raa<<" "<<rbb<<" "<<pairs<<" "<<open<<"\n";
 std::cout<<"GEOMETRIC "<<ga<<" "<<gb<<" "<<gmp<<"\n";
}
