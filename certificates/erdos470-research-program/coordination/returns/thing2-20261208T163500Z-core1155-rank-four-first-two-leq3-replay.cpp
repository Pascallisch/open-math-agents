// Signed: Thing 2. Exact (p,q,s,r) with specified first heights each at most three, last two arbitrary.
#include <cstdint>
#include <vector>
#include <iostream>
#include <cassert>
#include <algorithm>
#include <gmpxx.h>
using B=mpz_class; using U=__uint128_t; using Z=uint64_t;
static_assert(sizeof(unsigned long)==8);
constexpr U MAXU=~U(0);
int iP=1,iQ=1;
B big(U x){B a((unsigned long)(x>>64));a<<=64;a+=(unsigned long)x;return a;}
U narrow(const B&x){assert(x>=0);B top=x>>64;assert(mpz_sizeinbase(top.get_mpz_t(),2)<=64);return (U(top.get_ui())<<64)|x.get_ui();}
struct Pair {Z p,q,lo,hi; U X,S,F;};
Z total=0,oddtested=0,bone=0,both=0,wide=0,cross=0,fixed=0,hits=0,degenerate=0;
void report(const Pair &d,Z s,const B&r,int a,int b){
 if(r%d.p==0 || r%d.q==0 || r%s==0)return; // definitely composite
 B X=big(d.X), sa=1, ra=1;
 for(int i=0;i<a;++i)sa*=s;for(int i=0;i<b;++i)ra*=r;
 assert(385*X*sa*ra-big(d.S)*(s*sa-1)/(s-1)*(r*ra-1)/(r-1)==1);
 ++hits;std::cout<<"integer completion "<<d.p<<" "<<d.q<<" "<<s<<" "<<r<<" heights "<<iP<<","<<iQ<<","<<a<<","<<b<<"\n";
}
template<class I> int power_exp(I n,const I&p){
 if(n<1)return -1;
 int a=0;while(n%p==0){n/=p;++a;}return n==1?a:-1;
}
void fixed_height(const Pair&d,Z s,int a,const B&A,const B&S){
 ++fixed;
 assert(A>0);
 B L=S+1,r=(L+A-1)/A;
 if(r<=s||(r&1)==0)return;
 B c=S+A-A*r,w=L-r;
 if(c==0){
    if(w==0){assert(A==1 && r%d.p==0);++degenerate;}
    return;
 }
 if(w%c != 0)return;
 B n=w/c;int b=power_exp(n,r);
 if(b>=1)report(d,s,r,a,b);
}
void two_power(const Pair&d,Z s,U ur,int minA,U uG){
 B r=big(ur),G=big(uG),L=big(d.S)*r,M=big(d.S)*s,K=big(d.S)+B(s-1)*(r-1);
 B x=1;for(int i=0;i<minA;++i)x*=s;
 for(int a=minA;G*x<2*L;x*=s,++a){
   B den=G*x-L,num=M*x-K;
   if(den==0){if(num==0){assert(r%d.p==0);++degenerate;}continue;}
   if(num%den != 0)continue;
   B y=num/den;int b=power_exp(y,r);
   if(b>=2)report(d,s,r,a,b);
 }
 B y=r*r;
 for(int b=2;G*y<2*M;y*=r,++b){
   B den=G*y-M,num=L*y-K;
   if(den==0){if(num==0){assert(s%d.p==0);++degenerate;}continue;}
   if(num%den != 0)continue;
   B z=num/den;int a=power_exp(z,B(s));
   if(a>=minA)report(d,s,r,a,b);
 }
}
void checkr(const Pair&d,Z s,U N,U D,U r,int minA){
 ++oddtested;
 // Height b=1: [N-Dr]s^a=S(r+1)-(s-1).
 if(N>D*r){
    U u=N-D*r;
    if(d.S<=MAXU/(r+1)){
       U v=d.S*(r+1)-(s-1);
       if(v%u==0){int a=power_exp(v/u,U(s));if(a>=minA){++bone;report(d,s,big(r),a,1);}}
    }else{
       B uB=big(u),v=big(d.S)*(big(r)+1)-(s-1);
       if(v%uB==0){B w=v/uB;int a=power_exp(w,B(s));if(a>=minA){++bone;report(d,s,big(r),a,1);}}
    }
 }
 if(N<=D*(r-1))return;
 U G=N-D*(r-1),ss=U(s)*s;
 if(2*d.S<=MAXU/r){
    if(G>(2*d.S*r-1)/ss)return;
 }else if(big(G)*big(ss)>=2*big(d.S)*big(r))return;
 ++both;two_power(d,s,r,minA,G);
}
void check_s(const Pair&d,Z s){
 ++total;
 // Third height 1, with terminal exponent solved exactly.
 U S1=d.S*(s+1),A1=d.F*s-d.S;
 assert(A1>0);
 if(d.F*s<=2*d.S){
    U r=S1/A1+1;
    if(r>s&&(r&1)){
       U c=S1%A1,w=S1+1-r;
       if(c && w%c==0){
           int b=power_exp(w/c,r);
           if(b>=1)report(d,s,big(r),1,b);
       }else if(c==0 && w==0){assert(A1==1 && r%d.p==0);++degenerate;}
    }
 }
 // D_infty=F(s-1)-S; D_a=(D_infty*s^a+S)/(s-1).
 U v=U(d.F)*(s-1);
 if(v==d.S){assert((d.S+d.F)%s==0);return;}
 if(v<d.S){
    ++cross;B A=big(d.F)*s-big(d.S),S=big(d.S)*(s+1);
    A=s*A-big(d.S);S=s*S+big(d.S);
    for(int a=2;A>0;++a,A=s*A-big(d.S),S=s*S+big(d.S))fixed_height(d,s,a,A,S);
    return;
 }
 U D=v-d.S,N=U(d.S)*s;
 U hi=(N+2*D-1)/D;
 B bigA,bigS;
 if(d.F<=MAXU/(U(s)*s) && d.S<=MAXU/(U(s)*s+s+1)){
   U A=d.F*s*s-d.S*(s+1),S=d.S*(U(s)*s+s+1);
   assert(A>0);
   U lo=S/A+1;
   if(lo<=s)lo=s+1;
   if(hi<lo)return;
   if(hi-lo<=8){for(U r=lo|1;r<=hi;r+=2)checkr(d,s,N,D,r,2);return;}
   bigA=big(A);bigS=big(S);
 }else{
   bigA=big(d.F)*s*s-big(d.S)*(s+1);
   bigS=big(d.S)*(B(s)*s+s+1);
 }
 ++wide;
 for(int a=2;;++a){
    B low=bigS/bigA+1;
    if(low>big(hi))break;
    if(big(hi)-low<=8){
       // hi is bounded by N+2. No narrowing beyond uint128.
       U l=narrow(low);for(U r=l|1;r<=hi;r+=2)checkr(d,s,N,D,r,a);
       break;
    }
    fixed_height(d,s,a,bigA,bigS);
    bigA=s*bigA-big(d.S);bigS=s*bigS+big(d.S);
 }
}
int main(int argc,char**argv){
 if(argc==3){iP=std::stoi(argv[1]);iQ=std::stoi(argv[2]);}
 assert(1<=iP&&iP<=3&&1<=iQ&&iQ<=3);
 {U p=1600,q=200001,m=389;
 assert(384*p*p*p*p*(p*p*p*p)<(385*p*p*p*p-1)*(p-1)*(p-1)*(p-1)*(p-1));
 assert(384*(m+1)*(q+1)*q*(m*q*q*q)<(385*m*q*q*q-1)*m*(q-1)*(q-1));}
 const int M=200000;
 std::vector<bool> small(M+1);
 std::vector<int> ps;
 for(int p=2;p<=M;++p)if(!small[p]){
   if(p>=389)ps.push_back(p);
   if(1LL*p*p<=M)for(int m=p*p;m<=M;m+=p)small[m]=true;
 }
 std::vector<Pair> pairs; Z cap=0;
 for(Z p:ps){
  if(p>=1600)break;
  for(Z q:ps)if(q>p){
    U P=p,Q=q,pa=iP==1?P:iP==2?P*P:P*P*P,qb=iQ==1?Q:iQ==2?Q*Q:Q*Q*Q,X=pa*qb;
    U sp=(P*pa-1)/(P-1),sq=(Q*qb-1)/(Q-1);
    U S=384*sp*sq, lhs=385*X;
    if(S<=MAXU/(Q*Q) && lhs<=MAXU/((Q-1)*(Q-1))){ if(S*Q*Q<lhs*(Q-1)*(Q-1))break; }
    else if(big(S)*q*q<big(lhs)*(q-1)*(q-1))break;
    if(lhs<=S)continue;
    U F=lhs-S,lu=std::max(U(q+1),S/F+1),hu=(2*S+3*F-1)/F;
    if(lu>hu)continue;
    assert(hu<5000000000ULL);
    Z lo=lu,hi=hu;
    assert(S<=MAXU/(hu+4) && F<=MAXU/(hu+4) && S<=MAXU/2);
    pairs.push_back({p,q,lo,hi,X,S,F});cap=std::max(cap,hi);
  }
 }
 assert(cap<5000000000ULL);
 std::vector<uint32_t> flags((cap+64)/64);
 auto marked=[&](Z n){return flags[n>>6]&(1U<<((n>>1)&31));};
 auto mark=[&](Z n){flags[n>>6]|=1U<<((n>>1)&31);};
 for(Z p=3;p*p<=cap;p+=2)if(!marked(p))for(Z x=p*p;x<=cap;x+=2*p)mark(x);
 for(const auto&d:pairs)for(Z s=d.lo|1;s<=d.hi;s+=2)if(!marked(s))check_s(d,s);
 std::cout<<"pairs "<<pairs.size()<<" cap "<<cap<<" triples "<<total<<" terminal tests "<<oddtested
          <<" b=1 exact "<<bone<<" b>=2 envelope "<<both<<" wide "<<wide<<" crossing "<<cross
          <<" fixed "<<fixed<<" degenerate "<<degenerate<<" hits "<<hits<<"\n";
}
