// Counts arithmetic windows only. Never scans last-prime intervals or factors R.
#include <algorithm>
#include <array>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <vector>
using U=uint64_t; using W=__uint128_t; using Z=mpz_class;
Z num(U n){return Z(n);}
W pw(W x,int e){W p=1;while(e--)p*=x;return p;}
U cap(U P,U Q,int rem){
    auto ok=[&](U p){return W(104)*Q*pw(p+1,rem)>W(105)*P*pw(p,rem);};
    if(104*Q>=105*P)return 0;
    U l=1,h=2;while(ok(h))h*=2;
    while(h-l>1){U x=(h+l)/2;if(ok(x))l=x;else h=x;}
    return l;
}
struct Window {
    Z lo=1,hi=0;
    bool has(const Z& x)const{return lo<=x&&x<=hi;}
};
Z strictFloor(const Z& a,const Z& b){
    if(a<=0||b<=0)std::abort();
    return (a-1)/b;
}
struct Result{
 U triples=0,baseline=0,baseNonempty=0,order=0,boxes=0,boxesNonempty=0,gcd=0,gcdNonempty=0,height=0,heightNonempty=0;
 U branchPositive[3]={}, branchHeight[3]={};
 U maxb[2]={};
};
Result totals[2];
Z H0("300000000000000000000000000000000"),need;
std::vector<Z> xs{Z(1)};
std::vector<U> primes;
U closed[3]={};
Z heightCountSum;
bool keepHeight(const Z& x,U P,U Q,U z,U qmax=0){
    const Z M=105*num(P)*x, S=(208*x-16)*Q, d=2*M-S;
    if(d<=0)return false;
    Z q0=S/d+1;if(q0<z)q0=z;
    if(qmax && q0>qmax)return false;
    if(d*q0*q0>=2*S*q0+S+6)return false;
    return M*q0*(S*(q0+1)+6)>H0*(d*q0-S);
}
void triple(U p,U q,U r,U z){
    const U P=p*q*r,Q=(p+1)*(q+1)*(r+1);
    const U Uc=104*Q,C=8*Q;
    const Z A=105*num(P)-Uc, B=num(Uc), c=num(C);
    if(A==0)std::abort();
    Result& T=totals[A>0];++T.triples;
    Window W[3]; // above already at 3, above after 4, below after 4
    Z poolMax=0;
    U uc=0,u0=0;
    if(A<0){
       W[0].hi=strictFloor(c,-A);poolMax=W[0].hi;
    }else{
       U a=A.get_ui();
       U u1=2*Uc/a+1;
       uc=(Uc-1)/a;
       if(uc>=z){
          W[1].lo=(need-1)/(105*num(P)*uc)+1;
          W[1].hi=strictFloor(c*(uc+1),B-A*uc);
          poolMax=c*(Uc/a+1); // R317 deliberately pooled crude over-bound
       }else{
          // R317 pooled code allowed its positive over-branch even if the next prime could not enter it.
          poolMax=c*(Uc/a+1);
       }
       U old_u0=std::max(r+1,Uc/a+1);
       if(old_u0<=u1){
          Z v1=strictFloor(B*(old_u0+1),A*old_u0-B);
          Z rudimentary=c*(u1+1)*(v1+1)-3;
          if(rudimentary>poolMax)poolMax=rudimentary;
       }
       u0=std::max(z,Uc/a+1);
       if(u0<=u1){
          auto f=[&](U u){return strictFloor(B*u*(u+1),A*u-B);};
          auto g=[&](U u){return strictFloor((A+B)*u*(u+1),A*u-B);};
          Z pmax=std::max(f(u0),f(u1)), qmax=std::max(g(u0),g(u1));
          if(pmax>0&&qmax>0){
             W[2].lo=H0/(105*num(P)*pmax)+1;
             W[2].hi=c*qmax-3;
          }
       }
    }
    if(poolMax>=xs.back())std::abort();
    U before=std::upper_bound(xs.begin()+1,xs.end(),poolMax)-(xs.begin()+1);
    if(before){++T.baseNonempty;T.baseline+=before;T.maxb[0]=std::max(T.maxb[0],before);}
    Z coeff=B*(2*z+1)-A*z*z;
    if(coeff<=0)return;
    // x > R/coeff iff x >= floor(R/coeff)+1.
    Z ordered=(c*(z+1)*(z+1)-3)/coeff+1;
    U start=std::lower_bound(xs.begin()+1,xs.begin()+1+before,ordered)-xs.begin();
    if(start>before)return;
    T.order+=before-start+1;
    bool seenBox=false,seenGcd=false,seenHeight=false;
    U qg=std::gcd(P,Q);
    for(U b=start;b<=before;++b){
       const Z& x=xs[b];
       bool box[3]={W[0].has(x),W[1].has(x),W[2].has(x)};
       if(!box[0]&&!box[1]&&!box[2])continue;
       seenBox=true;++T.boxes;
       for(int j=0;j<3;++j)if(box[j])++T.branchPositive[j];
       if(qg>1)continue;
       // The seed guarantees gcd(2M,S) contains 6. Other divisors can be only
       // 5 or 7 or 13, the prefix primes, or another 3; 2M contains 2 and 3 only once each.
       // gcd with 13-power: Q is a unit at 13, by the seed output mask.
       // At 5/7, Q is a unit and 13^(odd) cannot equal 1 (orders 4/2).
       bool bad=false;
       for(U a:{p,q,r})if(mpz_fdiv_ui(x.get_mpz_t(),a)*13%a==1)bad=true;
       if(bad)continue;
       ++T.gcd;seenGcd=true;
       bool any=false;
       if(box[0]&&keepHeight(x,P,Q,z)){++T.branchHeight[0];any=true;}
       if(box[1]&&keepHeight(x,P,Q,z,uc)){++T.branchHeight[1];any=true;}
       if(box[2]&&keepHeight(x,P,Q,u0)){++T.branchHeight[2];any=true;}
       if(any){++T.height;seenHeight=true;T.maxb[1]=std::max(T.maxb[1],b);}
    }
    if(seenBox)++T.boxesNonempty;
    if(seenGcd)++T.gcdNonempty;
    if(seenHeight)++T.heightNonempty;
}
int main(){
    for(int b=1;b<=64;++b)xs.emplace_back(xs.back()*169);
    Z six=6*H0; mpz_sqrt(need.get_mpz_t(),six.get_mpz_t());++need;
    U sieve=4'000'000;
    std::vector<bool> composite(sieve/2+1);
    for(U p=3;p*p<=sieve;p+=2)if(!composite[p/2])for(U n=p*p;n<=sieve;n+=2*p)composite[n/2]=true;
    for(U p=101;p<=sieve;p+=2)if(!composite[p/2]&&p%5!=4&&p%7!=6&&p%13!=12)primes.push_back(p);
    U latePairs=0;
    for(U p:primes){
      if(p>211)break;
      U hi2=cap(p,p+1,4);if(!hi2){++closed[1];continue;}
      for(auto q=std::upper_bound(primes.begin(),primes.end(),p);q!=primes.end()&&*q<=hi2;++q){
        U hi3=cap(p*(*q),(p+1)*(*q+1),3);if(!hi3){++closed[2];continue;}
        if(hi3>=primes.back())return 3;
        ++latePairs;
        for(auto r=q+1;r+1!=primes.end()&&*r<=hi3;++r)triple(p,*q,*r,*(r+1));
      }
    }
    std::cout<<"early crossings skipped "<<closed[1]<<" "<<closed[2]<<"; continuing first pairs "<<latePairs<<"\n";
    for(int i=0;i<2;++i){
      const auto&t=totals[i];
      std::cout<<"sign "<<(i?"+":"-")<<"; triples "<<t.triples
       <<"; pooled "<<t.baseline<<" / "<<t.baseNonempty<<"; order "<<t.order
       <<"; boxes "<<t.boxes<<" / "<<t.boxesNonempty<<"; gcd "<<t.gcd<<" / "<<t.gcdNonempty
       <<"; height "<<t.height<<" / "<<t.heightNonempty<<"; max b "<<t.maxb[0]<<" -> "<<t.maxb[1]<<"\n";
      std::cout<<"branch slots"; for(auto a:t.branchPositive)std::cout<<" "<<a;
      std::cout<<"; after height";for(auto a:t.branchHeight)std::cout<<" "<<a;
      std::cout<<"\n";
    }
}
