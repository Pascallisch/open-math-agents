// g++ -O3 -std=c++20 high_direct_native.cpp -lgmpxx -lgmp -o high_direct_native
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
void check_pair(const Z& b, Word d, Word q, const Z& base, const Z& cut, Counts& ct, bool control=false) {
    // For r>=r0 and r<s, r*s=(b+x)(b+K/x)/d^2 decreases as x=dr-b rises.
    Z r0=b/d+1;
    if (r0<=q) r0=q+1;
    if (mpz_even_p(r0.get_mpz_t())) ++r0;
    Z x0=r0*d-b;
    Z s_num=b*(r0+1)-1;
    if (r0*x0>=s_num || base*r0*s_num<cut*x0) return;
    Z K=b*(b+d)-d, under=K-1, root;
    mpz_sqrt(root.get_mpz_t(),under.get_mpz_t());
    Z rmax=(b+root)/d;
    if (rmax<r0) return;
    Z mins=ceiling(cut,base*rmax);
    Z den=mins*d-b;
    if (den>0) {
        Z lim=(b+K/den)/d;
        if (lim<rmax) rmax=lim;
    }
    if (mpz_even_p(rmax.get_mpz_t())) --rmax;
    if (rmax<r0) return;
    ++ct.direct_pairs;
    Z xmax=rmax*d-b;
    auto hit=[&](const Z& x) {
        ++ct.divisors;
        Z y=K/x, num=y+b;
        if (!mpz_divisible_ui_p(num.get_mpz_t(),d)) return;
        Z r=(b+x)/d, s=num/d;
        if (q<r && r<s && mpz_odd_p(s.get_mpz_t()) && base*r*s>=cut) {
            ++ct.hits;
            if (!control) {
                std::cout<<"Ordered integer roots base="<<base<<" q="<<q<<" r="<<r<<" s="<<s<<std::endl;
                std::exit(2);
            } else assert(r==5 && s==7);
        }
    };
    assert(d<=~Word(0)/2);
    Word step=2*d;
    if (mpz_fits_ulong_p(xmax.get_mpz_t()) && mpz_sizeinbase(K.get_mpz_t(),2)<=192) {
        std::array<Word,3> words{};
        size_t len=0;
        mpz_export(words.data(),&len,-1,sizeof(Word),0,0,K.get_mpz_t());
        assert(len>0 && len<=3 && sizeof(Word)==8);
        Word x=x0.get_ui(), end=xmax.get_ui();
        for (;;) {
            ++ct.word_tests;
            Word rem=0;
            for (size_t i=len; i-->0;) rem=((Wide(rem)<<64)|words[i])%x;
            if (rem==0) hit(Z(x));
            if (end-x<step) break;
            x+=step;
        }
    } else {
        for (Z x=x0;x<=xmax;x+=step) {
            ++ct.large_tests;
            if (mpz_divisible_p(K.get_mpz_t(),x.get_mpz_t())) hit(x);
        }
    }
}
int main(int argc,char** argv) {
    assert(argc==2 && sizeof(Word)==8); unsigned e=std::stoul(argv[1]); assert(e>=55);
    Z cut; mpz_ui_pow_ui(cut.get_mpz_t(),10,e);
    Counts ctl; check_pair(62,23,3,1,35,ctl,true); assert(ctl.hits==1);
    Counts ctl2; check_pair(62,23,3,1,36,ctl2,true); assert(ctl2.hits==0);
    auto ps=primes(500000); Counts ct;
    assert(A/(B-A)==105661);
    Z v1,v2;mpz_ui_pow_ui(v1.get_mpz_t(),500001,4);mpz_ui_pow_ui(v2.get_mpz_t(),500000,4);
    assert(A*v1<B*v2);
    for (Word p:ps) {
        if (p<=105661 || std::gcd(p+1,B)!=1) continue;
        Word h=A*(p+1), gap=B*p-h;
        Word ql=std::max(p,h/gap)+1, qh=(3*h+4*h/p)/gap;
        if (ql>qh) continue;
        std::vector<std::pair<Word,Word>> todo{{ql,qh}};
        while (!todo.empty()) {
            auto [l,u]=todo.back();todo.pop_back();
            assert(gap*l>h);
            Z z=ceiling(Z(h)*(l+1),Z(gap*l-h));
            if (Z(M)*p*u*(2*z+1)*(Z(h)*(u+1)+1)*(z+1)<cut) continue;
            if (u-l>65535) {
                Word mid=l+(u-l)/2;todo.emplace_back(l,mid);todo.emplace_back(mid+1,u);continue;
            }
            ++ct.windows;
            prime_window(l,u,ps,[&](Word q) {
                if (std::gcd(q+1,B)!=1) return;
                ++ct.pairs;
                check_pair(Z(h)*(q+1),gap*q-h,q,Z(M)*p*q,cut,ct);
            });
        }
    }
    std::cout<<"10^"<<e<<" q windows "<<ct.windows<<" prime pairs "<<ct.pairs<<" direct pairs "<<ct.direct_pairs
             <<" word divisor tests "<<ct.word_tests<<" large divisor tests "<<ct.large_tests
             <<" successful divisions "<<ct.divisors<<" ordered odd completions "<<ct.hits<<std::endl;
}
