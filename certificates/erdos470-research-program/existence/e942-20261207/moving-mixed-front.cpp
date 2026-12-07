#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

using U = unsigned __int128;
using Z = mpz_class;

U mul(U a,U b) {assert(!b || a<=~U(0)/b);return a*b;}
Z big(U n) {Z v;mpz_import(v.get_mpz_t(),1,1,sizeof(n),0,0,&n);return v;}

// Test x*y <= a*b+c without truncating either product.
bool within(U x,U y,U a,U b,U c) {
    U left,right,combined;
    if(!__builtin_mul_overflow(x,y,&left) && !__builtin_mul_overflow(a,b,&right)
       && !__builtin_add_overflow(right,c,&combined)) return left<=combined;
    return big(x)*big(y)<=big(a)*big(b)+big(c);
}

struct Frontier {
    static constexpr int table_limit=20000;
    const U power4=U(317)*317*317*317;
    const U sigma4=(317*power4-1)/316;
    std::vector<int> primes,singles;
    std::array<int,6> head{};
    uint64_t six=0, pairs=0, repeated=0, singleton=0;
    int low=0,high=table_limit;

    Frontier(){
        std::vector<bool> possible(table_limit+1,true);
        for(int n=2;n<=table_limit;++n) if(possible[n]){
            for(int j=2*n;j<=table_limit;j+=n) possible[j]=false;
            if(n>942){primes.push_back(n);
                if(n%3==1 && std::gcd(n+1,105*157*317)==1) singles.push_back(n);}
        }
    }

    void emit(char kind,U r,U q){
        std::cout<<kind;
        for(int p:head) std::cout<<' '<<p;
        std::cout<<' '<<big(r)<<' '<<big(q)<<'\n';
        if(kind=='P')++pairs;else if(kind=='R')++repeated;else ++singleton;
    }

    void first_single(int q,U a,U b,U P,U Q){
        U d4=mul(b-a,q);
        if(d4<=a) return;
        d4-=a;
        U bq=mul(b,q),aq=mul(a,q+1), first=bq/d4;
        first=std::max(first,U(q+1));
        U dinf=mul(Q-P,q);
        if(dinf<=P){emit('S',0,q);return;}
        dinf-=P;
        U last=(mul(Q,q)-1)/dinf;
        if(first>last)return;
        if(last-first>4){emit('S',0,q);return;}
        for(U r=first;r<=last;++r){
            if(r%2==0 || r%3==0 || std::find(head.begin(),head.end(),r)!=head.end())continue;
            // At e=4 and minimum r-height, a positive shifted surplus already overshoots.
            // For r >= first > floor(bq/d4), its coefficient is nonpositive.
            if(r<=bq/d4){
                U coefficient=bq-mul(d4,r);
                Z z=big(r)*big(r);
                if(r%3==1)z*=big(r);
                if(z*big(coefficient)>big(aq)+157*(big(r)-1)) continue;
            }
            emit('P',r,q);
        }
    }

    void first_repeated(int r,U a,U b,U P,U Q){
        U rd4=mul(b-a,r), ra=mul(a,r), eta=a+157*U(r-1);
        U z=U(r)*r;
        if(r%3==1)z*=r;
        if(rd4<b && z>(a-1)/(b-rd4))return;
        U rsat=mul(Q-P,r);
        if(rsat<=Q){emit('R',r,0);return;}
        U j=rsat-Q;
        U top=(mul(P,r)-1)/j;
        if(top)top-=(top-1)%6;
        if(top<=U(r) || top<=U(head.back()))return;
        if(rd4>=b){
            U j4=rd4-b;
            // If top already exceeds the e=4 saturation quotient the lower comparison is automatic.
            if(j4 && top>ra/j4){emit('R',r,0);return;}
            U residual=ra-mul(j4,top);
            if(!within(z,residual,a,top,eta))return;
        } else {
            Z res=big(ra)+big(b-rd4)*big(top);
            if(big(z)*res>big(a)*big(top)+big(eta))return;
        }
        emit('R',r,0);
    }

    void grow(int start,int n,U A,U B){
        // A/B is the index from the singleton prefix, normalized by 104/105.
        U P=mul(A,317),Q=mul(B,316);
        assert(P<Q);
        if(n==6){
            ++six;
            U a=mul(A,sigma4), b=mul(B,power4);
            U end=(mul(Q,2)-1)/(Q-P);
            assert(end<table_limit);
            for(int p:primes){
                if(U(p)>end)break;
                if(std::find(head.begin(),head.end(),p)!=head.end())continue;
                if(p>head.back() && p%3==1 && std::gcd(p+1,105*157*317)==1)
                    first_single(p,a,b,P,Q);
                first_repeated(p,a,b,P,Q);
            }
            return;
        }
        U lower=mul(Q,946),upper=mul(P,947);
        assert(lower>upper);
        U end=(mul(lower,7-n)-1)/(lower-upper);
        assert(end<table_limit);
        for(int i=start;i<int(singles.size()) && U(singles[i])<=end;++i){
            int p=singles[i];
            if(n==0 && (p<low || p>high))continue;
            head[n]=p;
            grow(i+1,n+1,mul(A,p+1),mul(B,p));
        }
    }
};

int main(int argc,char**argv){
    Frontier f;
    if(argc==2 && std::string(argv[1])=="controls"){
        // Exact shifted completions, with induced coefficients in place of the six-singleton prefix.
        struct Control {uint64_t A,B;int r,q;};
        const Control cases[]={{9258929210194099313ULL,9306408097327423857ULL,1013,1033},
                               {6005769319936445137ULL,6036290429634309997ULL,1103,997}};
        for(const auto &c:cases){
            U a=mul(c.A,f.sigma4),b=mul(c.B,f.power4),P=mul(c.A,317),Q=mul(c.B,316);
            Z r=c.r,q=c.q;
            assert(big(a)*(r*r+r+1)*(q+1)==big(b)*r*r*q+157);
            if(c.r<c.q)f.first_repeated(c.r,a,b,P,Q);
            else f.first_single(c.q,a,b,P,Q);
        }
        assert(f.repeated==1 && f.pairs==1);
        return 0;
    }
    if(argc==3){f.low=std::stoi(argv[1]);f.high=std::stoi(argv[2]);}
    f.grow(0,0,104,105);
    std::cerr<<"six prefixes "<<f.six<<" fixed pairs "<<f.pairs<<" fixed small repeated "
             <<f.repeated<<" fixed small singleton "<<f.singleton<<"\n";
}
