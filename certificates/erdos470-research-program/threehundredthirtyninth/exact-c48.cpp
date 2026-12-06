// Independent E=6 replay. All suffix comparisons exact; all terminal heights inverted.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using u = uint64_t;
using w = unsigned __int128;
struct bound {u num,den;};
u B,cut;
bool allow5;
std::vector<u> P;
std::vector<std::vector<bound>> U;
struct counts {u nodes=0,gcd=0,def=0,index=0,term1=0,term2=0,hit=0;} cnt;
u mulmod(u x,u y,u n){return (w)x*y%n;}
u powmod(u x,u y,u n){
    u z=1;
    for(;y;y>>=1,x=mulmod(x,x,n))if(y&1)z=mulmod(z,x,n);
    return z;
}
bool prime(u n){
    if(n<2)return false;
    for(u p:{2,3,5,7,11,13,17,19,23,29,31,37}){
        if(n%p==0)return n==p;
    }
    u d=n-1,j=0;
    while(!(d&1)){d/=2;++j;}
    for(u b:{2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}){
        if(b%n==0)continue;
        u x=powmod(b%n,d,n);
        if(x==1 || x==n-1)continue;
        u k=1;
        for(;k<j;++k){x=mulmod(x,x,n);if(x==n-1)break;}
        if(k==j)return false;
    }
    return true;
}
void report(u A,u S,u p,u Q,u e,u last){
    if(p<=last||p%2==0||p==3||p==5&&!allow5||Q>B/A)return;
    if(e==1)++cnt.term1;
    else ++cnt.term2;
    if(!prime(p))return;
    ++cnt.hit;
    assert((w)S*((w)Q*p-1)/(p-1)==(w)2*A*Q+6);
    std::cout<<"CANDIDATE "<<A*Q<<" prefix "<<A<<" prime "<<p<<" height "<<e<<std::endl;
}
void terminal(u A,u S,u last){
    assert(2*A>S);
    const u d=2*A-S;
    if(S>6 && (S-6)%d==0){
        const u p=(S-6)/d;
        if(p)report(A,S,p,p,1,last);
    }
    const u p=(2*A)/d,L=2*A-p*d;
    if(p<=last || p<5 || (!allow5&&p==5) || p%2==0 || !L || p>B/A/p)return;
    const w num=(w)S+(w)6*(p-1);
    if(num%L)return;
    const w Q=num/L;
    if(Q>B/A)return;
    u y=(u)Q,e=0;
    while(y>1&&y%p==0){y/=p;++e;}
    if(y==1&&e>=2)report(A,S,p,(u)Q,e,last);
}
void dfs(size_t i,u A,u S,u last) {
    ++cnt.nodes;
    if(S>=2*A){++cnt.def;return;}
    if(3%std::gcd(A,S)){++cnt.gcd;return;}
    terminal(A,S,last);
    const u room=B/A;
    for(size_t j=i;j<U.size();++j){
        const u p=P[j];
        if(p*(p+2)>room)break;
        auto &T=U[j];
        const bound &q=*(std::upper_bound(T.begin(),T.end(),room,
           [](u val,const bound &b){return val<b.num;})-1);
        if((w)S*q.num<=(w)2*A*q.den){++cnt.index;break;}
        if(S%p==0)continue;
        const u cap=room/(p+2);
        for(u Q=p,prod=1+p;Q<=cap;Q*=p,prod+=Q)
            dfs(j+1,A*Q,S*prod,p);
    }
}
int main(int argc,char **argv){
    assert(argc==6);
    B=std::stoull(argv[1]);cut=std::stoull(argv[2]);allow5=std::stoull(argv[3]);
    const u lo=std::stoull(argv[4]),hi=std::stoull(argv[5]);
    assert(B<=10000000000000000000ULL && cut>=100 && cut<=10000000 && lo>=1 && lo<=hi);
    std::vector<bool> c(cut+10001);
    for(u p=2;p*p<c.size();++p)if(!c[p])
        for(u m=p*p;m<c.size();m+=p)c[m]=true;
    for(u p=allow5?5:7;p<c.size();++p)if(!c[p])P.push_back(p);
    const size_t n=std::lower_bound(P.begin(),P.end(),cut)-P.begin();
    assert(P.size()-n>=28);
    U.resize(n);
    for(size_t i=0;i<n;++i){
        auto &T=U[i];
        T.push_back({1,1});
        for(size_t j=i;j<P.size();++j){
            const auto prev=T.back();const u p=P[j];
            if(p>B/prev.num)break;
            T.push_back({prev.num*p,prev.den*(p-1)});
        }
    }
    for(u a=1,Q=3;Q<=B && a<=hi;++a,Q*=3){
        if(a<lo)continue;
        cnt={};
        // The independently checked positive-excess height floor of R335.
        if(Q>3 && (w)Q*((w)3*Q-10)>B) {
            std::cout<<"height bound excludes "<<a<<std::endl;
            continue;
        }
        dfs(0,Q,(3*Q-1)/2,3);
        std::cout<<"complete a="<<a<<" nodes "<<cnt.nodes<<" gcd "<<cnt.gcd<<" def "
          <<cnt.def<<" index "<<cnt.index<<" terminal single "<<cnt.term1
          <<" repeated "<<cnt.term2<<" candidates "<<cnt.hit<<std::endl;
        if(cnt.hit && !allow5)return 3;
    }
}
