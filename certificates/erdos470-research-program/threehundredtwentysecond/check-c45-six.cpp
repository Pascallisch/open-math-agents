// Complete the six factor-timeout windows by a direct integer scan.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
using U=uint64_t; using W=__uint128_t;
std::string str(W n) {
    if(n==0)return "0";
    std::string a;
    for(;n;n/=10)a.push_back('0'+(n%10));
    std::reverse(a.begin(),a.end());
    return a;
}
U square_sigma(U m){
    U s=1;
    for(U p=3;p<=m/p;p+=2){
        if(m%p)continue;
        U z=1,w=1;
        do{m/=p;z*=p;w+=z;z*=p;w+=z;}while(m%p==0);
        s*=w;
    }
    return m==1?s:s*(1+m+m*m);
}
U sqr(W t){
    U a=0,b=1;
    while(W(b)*b<=t){assert(b<(U(1)<<63));b*=2;}
    while(b-a>1){
        U k=a+(b-a)/2;
        if(W(k)*k<=t)a=k;else b=k;
    }
    return a;
}
int main(){
    U total=0,hit=0;
    for(auto [m,p]:{std::pair<U,U>{2883045,163021},{2883045,164071},
          {7509315,107741},{7509315,108247},{7509315,108293},{7509315,108421}}){
        U s=square_sigma(m);
        assert(s<2*m*m);
        U d=2*m*m-s;
        assert(W(d)*p>s);
        W wide_a=W(s)*(p+1),wide_c=W(d)*p-s;
        assert(wide_a==U(wide_a)&&wide_c==U(wide_c));
        U A=wide_a,c=wide_c,g=std::gcd(A,c);
        assert(g&&6%g==0&&m%p&&d>0&&c>0);
        U a=A/g,b=c/g;
        W t=W(a)*a+W(b)*(a-6/g);
        U lo=std::max(p+2,a/b+1)|1,hi=(W(a)+sqr(t-1))/b;
        U seen=0,divisors=0;
        for(U q=lo;q<=hi;q+=2){
            W u=W(b)*q-a;
            assert(u>0&&u*u<t);
            ++seen;
            if(t%u)continue;
            ++divisors;
            W v=t/u;
            if((v+a)%b)continue;
            W r=(v+a)/b;
            if(r<=q||r%2==0)continue;
            ++hit;
            std::cout<<"PAIR "<<m<<' '<<p<<' '<<q<<' '<<str(r)<<'\n';
        }
        total+=seen;
        std::cout<<"window "<<m<<' '<<p<<" odd_positions "<<seen
                 <<" factor_divisions "<<divisors<<'\n';
    }
    std::cout<<"total "<<total<<" ordered_odd_pairs "<<hit<<'\n';
    assert(hit==0);
}
