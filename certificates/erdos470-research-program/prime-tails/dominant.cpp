// Verify the discrete-log certificate and bound the unsieved reciprocal mass.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using U=std::uint64_t;
using W=__uint128_t;
constexpr int Y=40000000;
constexpr int Z=1000000000;
constexpr U scale=U(1)<<45;
U ceiling(U x,U y){return (x+y-1)/y;}
U power(U b,U e,U m){
    U s=1;
    while(e){if(e%2)s=s*b%m; b=b*b%m; e/=2;}
    return s;
}
std::vector<int> factors(int n,const std::vector<std::uint16_t>& sp){
    std::vector<int> f;
    while(n>1){
        int q=sp[n]?sp[n]:n;
        f.push_back(q);
        do{n/=q;}while(n%q==0);
    }
    return f;
}
void envelope(const std::string& output){
    std::vector<bool> composite(32000,false);
    std::vector<int> primes;
    for(int i=2;i<32000;++i)if(!composite[i]){
        primes.push_back(i);
        for(int j=i*i;j<32000;j+=i)composite[j]=true;
    }
    // Quadratic reciprocity, as 7 and 4159 both equal 3 modulo 4, their signs cancel.
    std::vector<int> symbols(4159,-1);
    for(int i=1;i<4159;++i)symbols[i*i%4159]=1;
    constexpr int period=8*7*4159;
    std::vector<bool> permitted(period,false);
    for(int a=1;a<period;a+=2)if(a%7 && a%4159){
        int u=a%8,v=a%7;
        int leg2=(u==1||u==7)?1:-1;
        int leg7=(v==1||v==2||v==4)?1:-1;
        permitted[a]=(leg2*leg7*symbols[a%4159]==1);
    }
    U count=0,sum=0,all=0;
    constexpr int block=1<<18;
    for(int l=Y+1;l<Z;l+=2*block){
        int size=std::min(block,(Z-l)/2+1);
        std::vector<char> ok(size,1);
        for(U p:primes){
            if(p==2)continue;
            if(p*p>U(l)+2*size-2)break;
            U b=std::max(p*p,ceiling(l,p)*p);
            if(b%2==0)b+=p;
            for(U i=(b-l)/2;i<U(size);i+=p)ok[i]=0;
        }
        for(int i=0;i<size;++i)if(ok[i]){
            int q=l+2*i;
            ++all;
            if(q<Y+100000)assert(permitted[q%period]==(power(58226,(q-1)/2,q)==1));
            if(permitted[q%period]){++count;sum+=ceiling(scale,q);}
        }
    }
    std::ofstream f(output);f<<count<<" "<<sum<<" "<<all<<"\n";
    std::cout<<"tail interval primes "<<all<<" eligible "<<count<<" scaled reciprocal ceiling "<<sum<<"\n";
}
void verify(int top,const std::string& envelope_file){
    U count,sum,all;
    std::ifstream env(envelope_file);
    if(!(env>>count>>sum>>all))std::abort();
    std::vector<std::uint16_t> sp(Y+1);
    for(int p=2;p*p<=Y;++p)if(!sp[p])
        for(int j=p*p;j<=Y;j+=p)if(!sp[j])sp[j]=p;
    int cert_q=0,d=0,t=0;
    auto next=[&](){if(!(std::cin>>cert_q>>d>>t))cert_q=0;};
    next();
    const int terms=(top-11)/20+1;
    std::vector<U> mass(terms);
    std::vector<bool> valid(terms,true);
    U tested=0,logs=0,touched=0;
    for(int q=2;q<=Y;++q)if(!sp[q]){
        ++tested;
        if(q==2||q==137)continue;
        if(935%q==0){
            // q divides the denominator exactly once. Mark with the period modulo q².
            int mod=q*q,step=power(137,20,mod),x=power(137,12,mod),start=x;
            int j=0;
            do{
                if(x==58226%mod){
                    int ord=1,y=step;while(y!=1){y=U(y)*step%mod;++ord;}
                    for(int i=j;i<terms;i+=ord)valid[i]=false;
                }
                x=U(x)*step%mod;++j;
            }while(x!=start);
            continue;
        }
        U g=power(137,20,q),v=U(58226%q)*power(power(137,12,q),q-2,q)%q;
        if(cert_q && cert_q<q)std::abort();
        if(cert_q!=q){
            if(!v)continue;
            int bound=(q-1)/std::gcd(q-1,20);
            if(power(v,bound,q)!=1)continue;
            // Trim all redundant prime factors off a multiple of the true order of g.
            for(int ell:factors(bound,sp))
                while(bound%ell==0 && power(g,bound/ell,q)==1)bound/=ell;
            if(power(v,bound,q)==1)std::abort();
            continue;
        }
        assert(t>=0 && t<d && d>0 && (q-1)%d==0);
        assert(power(g,t,q)==v && power(g,d,q)==1);
        for(int ell:factors(d,sp))assert(power(g,d/ell,q)!=1);
        ++logs;
        bool allowed=q>150||q==67||q==73||q==107;
        for(int j=t;j<terms;j+=d){
            ++touched;
            if(allowed)mass[j]+=ceiling(scale,q);
            else valid[j]=false;
        }
        next();
    }
    assert(!cert_q);
    // Y^2 > 137^7. Hence 14 times the number of large bases is at most 21+2(e+1).
    W max_numer=0;
    U kept=0,unresolved=0;
    int peak=0;
    for(int j=0;j<terms;++j)if(valid[j]){
        ++kept;
        int e=11+20*j;
        U max_k=(21+2*U(e+1))/14;
        W lhs=W(Z)*(mass[j]+sum)+W(scale)*max_k;
        assert(lhs>=W(scale)*count);
        W numer=lhs-W(scale)*count;
        if(numer>max_numer){max_numer=numer;peak=e;}
        if(935*numer>=W(113)*scale*Z){
            if(unresolved<5)std::cout<<"requires further testing "<<e<<"\n";
            ++unresolved;
        }
    }
    std::cout<<"e <= "<<top<<" progression members "<<terms<<" primes checked "<<tested
             <<" log rows "<<logs<<" modular visits "<<touched<<" eligible exponents "<<kept
             <<" maximum scaled upper (rounded up) "<<U((max_numer+Z-1)/Z)<<" scale "<<scale
             <<" at e "<<peak<<" unresolved "<<unresolved<<"\n";
}
int main(int argc,char** argv){
    if(argc==3 && std::string(argv[1])=="envelope")envelope(argv[2]);
    else if(argc==4 && std::string(argv[1])=="verify")verify(std::stoi(argv[2]),argv[3]);
    else return 1;
}
