#include <gmpxx.h>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>

using Z=mpz_class;
constexpr unsigned long R=3600000, P=250669916, lower=1205257;
std::vector<unsigned char> primes(unsigned long limit){
    std::vector<unsigned char> v(limit/2+1,1);v[0]=0;
    for(unsigned long i=3;i*i<=limit;i+=2)if(v[i/2])
        for(unsigned long j=i*i;j<=limit;j+=2*i)v[j/2]=0;
    return v;
}
struct Counts { unsigned long inputs=0, reduced=0, close=0, integral=0, hits=0; };
bool reconstruct(const Z& W,const Z& h,const Z& s,const Z& E,const Z& p,unsigned long low,unsigned long top,Counts& c){
    const Z d=2*h-s;
    const Z numerator=d*W+E;
    if(numerator%s!=0)return false;
    const Z v=numerator/s-1;
    if(v<=0 || W<=0 || v*v<=4*W)return false;
    const Z discriminant=v*v-4*W;
    if(!mpz_perfect_square_p(discriminant.get_mpz_t()))return false;
    Z root;mpz_sqrt(root.get_mpz_t(),discriminant.get_mpz_t());
    Z r=(v-root)/2,q=(v+root)/2;
    if(r*q!=W)return false;
    ++c.integral;
    if(r<=low || r>=top || r>=p || q<=p)return false;
    // Every retained integer pair is reported, even prior to primality testing.
    ++c.hits;std::cout<<"PAIR "<<r<<" "<<p<<" "<<q<<" E "<<E<<std::endl;
    return true;
}
void solve(const Z& h,const Z& s,const Z& E,const Z& p,unsigned long low,unsigned long top,Counts& c){
    ++c.inputs; const Z d=2*h-s;
    if(d<=0)return;
    Z g;mpz_gcd(g.get_mpz_t(),d.get_mpz_t(),s.get_mpz_t());
    if(E%g!=0)return;
    ++c.reduced; Z m=s/g, inv,unit=d/g;
    mpz_invert(inv.get_mpz_t(),unit.get_mpz_t(),m.get_mpz_t());
    Z W=(-E/g)*inv%m;if(W<0)W+=m;
    reconstruct(W,h,s,E,p,low,top,c);
    // If W>=s/g then 0<d*r-s < g*r*(r+1) (for E>0).
    // The submitted runs guarantee that the right hand side is below d.
    if(E<=0 || d<=g*top*(top+1))throw std::runtime_error("insufficient first-prime separation");
    const Z r=s/d+1;
    if(r<=low || r>=top || r>=p)return;
    const Z a=d*r-s;
    if(a>=g*r*(r+1))return;
    ++c.close;
    const Z num=s*(r+1)-E;
    if(num<=0 || num%a!=0)return;
    W=r*(num/a);if(W>=m)reconstruct(W,h,s,E,p,low,top,c);
}
int main(){
    // Synthetic positive-excess controls, using the same product reconstruction.
    Counts control; const Z p0=7,h0=3*2401,s0=4*2801;
    const Z testE=6*12*s0-2*h0*55;
    solve(h0,s0,testE,p0,3,6,control);if(control.hits!=1)return 2;
    auto prime=primes(P);
    const Z H("146952546135759"),S("293904846080000");
    for(unsigned b:{2,3,4}){
        Counts c;
        for(unsigned long x=lower+2;x<=P;x+=2){
            if(!prime[x/2])continue;
            // r and q are singleton factors. Both are 1 mod 3 since 3|N.
            // Consequently S*sigma(x^b) is 2 mod 3.
            if((b==3 && x%3!=1)||(b!=3 && x%3!=2))continue;
            Z p=x,v=p*p;if(b>=3)v*=p;if(b==4)v*=p;
            const Z h=H*v,s=S*((v*p-1)/(p-1));
            solve(h,s,2,p,lower,R,c);
            if(c.hits){std::ofstream("ALERT-middle.txt")<<x<<" "<<b<<std::endl;return 3;}
        }
        std::cout<<"b "<<b<<" inputs "<<c.inputs<<" congruent "<<c.reduced<<" close "<<c.close<<" integer_pairs "<<c.integral<<" hits "<<c.hits<<std::endl;
    }
    return 0;
}
