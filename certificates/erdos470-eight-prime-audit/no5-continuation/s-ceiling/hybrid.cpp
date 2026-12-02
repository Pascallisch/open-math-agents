// g++ -O3 -std=c++20 high_direct_native.cpp -lgmpxx -lgmp -o high_direct_native
#ifdef NDEBUG
#error "This proof checker requires enabled assertions"
#endif
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using Word = unsigned long;
using Wide = __uint128_t;
using Z = mpz_class;
constexpr Word A = 16588800, B = 16588957, M = 3*B;
struct Counts {
    Word windows{}, pairs{}, direct_pairs{}, word_tests{}, large_tests{}, divisors{}, hits{};
};
Z ceiling(const Z& a, const Z& b) {
    Z res; mpz_cdiv_q(res.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t()); return res;
}
std::vector<Word> primes(Word n) {
    std::vector<bool> flags(n+1,true); flags[0]=flags[1]=false;
    for (Word i=2;i*i<=n;++i) if (flags[i])
        for (Word j=i*i;j<=n;j+=i) flags[j]=false;
    std::vector<Word> ans;
    for (Word i=2;i<=n;++i) if (flags[i]) ans.push_back(i);
    return ans;
}
template <class F>
void prime_window(Word lo, Word hi, const std::vector<Word>& ps, F callback) {
    Word first=lo|1UL; if (first>hi) return;
    std::vector<unsigned char> flags((hi-first)/2+1,1);
    for (Word p: ps) {
        if (p==2) continue;
        if (p*p>hi) break;
        Word v=std::max(p*p, ((first+p-1)/p)*p);
        if (!(v&1)) v+=p;
        for (;v<=hi;v+=2*p) flags[(v-first)/2]=0;
    }
    for (Word i=0;i<flags.size();++i) if (flags[i]) callback(first+2*i);
}
struct LastCounts {Word first{},integers{},q{},term{},tests{},hits{};};
void last_tail(Word q,const Z& b,Word d,const Z& threshold,LastCounts& ct,bool control=false) {
    if(mpz_gcd_ui(nullptr,b.get_mpz_t(),d)!=1)return;
    Z r0=b/d+1;if(r0<=q)r0=q+1;if(mpz_even_p(r0.get_mpz_t()))++r0;
    Z x0=r0*d-b, num=b*(r0+1)-1;
    if(r0*x0>=num || num<threshold*x0)return;
    Z K=b*(b+d)-d, den=threshold*d-b;assert(den>0);
    Z top=K/den,near=K-1,root;mpz_sqrt(root.get_mpz_t(),near.get_mpz_t());
    if(root<top)top=root;
    if(top<x0)return;
    ++ct.term;
    for(Z x=x0;x<=top;x+=2*d) {
        ++ct.tests;
        if(!mpz_divisible_p(K.get_mpz_t(),x.get_mpz_t()))continue;
        Z y=K/x,snum=b+y;
        if(!mpz_divisible_ui_p(snum.get_mpz_t(),d))continue;
        Z r=(b+x)/d,ss=snum/d;
        if(q<r && r<ss && ss>=threshold && mpz_odd_p(ss.get_mpz_t())) {
            ++ct.hits;
            if(control) {assert(r==5 && ss==7);continue;}
            std::cout<<"ROOT q "<<q<<" r "<<r<<" s "<<ss<<std::endl;std::exit(2);
        }
    }
}
Z divisor_bound(Word q,Word h,Word g,const Z& threshold) {
    Word d=g*q-h;
    Z b=Z(h)*(q+1), denominator=Z(d)*threshold-b;
    assert(denominator>0);
    return (b*(b+d)-d)/denominator;
}
int main(int argc,char** argv) {
    assert(argc==3 && sizeof(Word)==8);
    unsigned exponent=std::stoul(argv[1]);
    Word width=std::stoul(argv[2]);
    assert(exponent>=25 && width>=1 && width<1000000000);
    Z threshold;mpz_ui_pow_ui(threshold.get_mpz_t(),10,exponent);
    LastCounts ct,t;
    last_tail(3,62,23,7,t,true);assert(t.hits==1);
    t={};last_tail(3,62,23,8,t,true);assert(!t.hits);
    auto ps=primes(500000);
    assert(A/(B-A)==105661);
    Z v1,v2;mpz_ui_pow_ui(v1.get_mpz_t(),500001,4);mpz_ui_pow_ui(v2.get_mpz_t(),500000,4);assert(A*v1<B*v2);
    Word pieces=0,small_indices=0;
    for(Word p:ps) {
        if(p<=105661 || std::gcd(p+1,B)!=1)continue;
        Word h=A*(p+1),g=B*p-h,lo=std::max(p,h/g)+1,Q=(3*h+4*h/p)/g;
        if(lo>Q)continue;
        assert(threshold>Z(h)*(Q+1));
        Word hi=std::min(Q,lo+width-1);
        if(hi<Q) {
            Word L=hi+1;
            Z xmax=std::max(divisor_bound(L,h,g,threshold),divisor_bound(Q,h,g,threshold));
            assert(mpz_fits_ulong_p(xmax.get_mpz_t()));
            if(xmax>0) {
                std::cout<<"Small "<<p<<" "<<L<<" "<<Q<<" "<<xmax<<"\n";
                ++pieces;small_indices+=(xmax.get_ui()+1)/2;
            }
        }
        Z big=Z(h)*(hi+1);
        Z cap=big*(big+1)/(threshold-big+1),high=(cap+h)/g;
        if(high<lo)continue;
        if(high<hi)hi=high.get_ui();
        ++ct.first;ct.integers+=hi-lo+1;
        for(Word l=lo;l<=hi;l+=200000) {
            Word u=std::min(hi,l+199999);
            prime_window(l,u,ps,[&](Word q){
                if(std::gcd(q+1,B)!=1)return;
                ++ct.q;last_tail(q,Z(h)*(q+1),g*q-h,threshold,ct);
            });
        }
    }
    std::cout<<"Total "<<exponent<<" "<<width<<" "<<pieces<<" "<<small_indices<<" "<<ct.first<<" "<<ct.integers<<" "
             <<ct.q<<" "<<ct.term<<" "<<ct.tests<<" "<<ct.hits<<std::endl;
}
