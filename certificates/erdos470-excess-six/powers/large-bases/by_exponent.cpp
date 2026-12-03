// Independent enumeration by the exponent first, followed by a factored two-prime equation.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using U=unsigned long;
using Z=mpz_class;
static_assert(sizeof(U)>=8);

std::vector<U> primes(U hi) {
    std::vector<bool> a(hi+1,true);
    std::vector<U> out;
    for(U p=2;p<=hi;++p) if(a[p]) {
        out.push_back(p);
        if(p<=hi/p) for(U q=p*p;q<=hi;q+=p) a[q]=false;
    }
    return out;
}

Z gcd_z(const Z& a,const Z& b) {
    Z g; mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;
}
Z root(const Z& v) {
    Z r;mpz_sqrt(r.get_mpz_t(),v.get_mpz_t());return r;
}

struct Row { Z B,V; U last,pcap; };
struct Search {
    std::vector<U> one,small,table;
    std::vector<Row> rows;
    U above;
    U exponent_count=0, prime_trials=0, integral=0, maxa=0;
    Search(U cutoff,U previous):small(primes(cutoff)),above(previous) {
        for(U p:small) if(p%3==1) one.push_back(p);
    }

    void subsets(const Z& B,const Z& V,U last,std::size_t i) {
        if(gcd_z(B,V)!=1 || 13*V>=18*B) return;
        Z n=3*V,d=2*B;
        if(n>2*d) {
            // Largest deficient exponent, starting from 3 squared.
            Z x=9;
            while((9*x-1)*V<12*x*B) x*=3;
            n=(3*x-1)*V;
            d=2*x*B;
        }
        assert(n<2*d);
        Z coarse=(3*n)/(2*d-n); // (1+1/p)^2 <= 1+3/p
        assert(coarse.fits_ulong_p());
        if(coarse>last && last>above) rows.push_back({B,V,last,coarse.get_ui()});
        for(std::size_t j=i;j<one.size();++j) subsets(B*one[j],V*(one[j]+1),std::max(last,one[j]),j+1);
    }

    void prepare() {
        subsets(1,1,5,0);
        for(U p:small)
            if(p>=7 && p%3==2 && p%9!=8) subsets(p,p+1,p,0);
        U lim=0;
        for(const auto& r:rows) lim=std::max(lim,r.pcap);
        table=primes(lim);
        std::cout<<"coarse prefixes "<<rows.size()<<" coarse penultimate bound "<<lim<<"\n"<<std::flush;
    }

    void check(const Row& r) {
        const Z& B=r.B; const Z& V=r.V;
        Z Smax=V*(r.pcap+1);
        Z ceiling=Smax*(3*Smax+1)+12;
        if(3*V>4*B) {
            Z local=(V-1)/(3*V-4*B);
            if(local<ceiling) ceiling=local;
        }
        std::vector<U> possible;
        for(auto it=std::upper_bound(table.begin(),table.end(),r.last);it!=table.end() && *it<=r.pcap;++it) {
            U p=*it;
            if((V*(p+1))%9!=0 && mpz_divisible_ui_p(V.get_mpz_t(),p)==0 &&
               std::gcd(p+1,mpz_fdiv_ui(B.get_mpz_t(),p+1))==1) possible.push_back(p);
        }
        Z X=9;
        for(U a=2;X<=ceiling;++a,X*=3) {
            Z n=X*B,s=((3*X-1)/2)*V;
            if(s>=2*n) break;
            Z g=gcd_z(2*n,s);
            if(6%g!=0) continue;
            ++exponent_count;
            maxa=std::max(maxa,a);
            Z d=(2*n-s)/g,b=s/g,e=Z(6)/g;
            Z F=(2*n/g)*b-d*e;
            Z upper=(b+root(F-1))/d,lower=b/d;
            if(upper<=r.last || lower>=r.pcap)continue;
            U lo=std::max(r.last,lower.get_ui());
            U hi=upper>=r.pcap?r.pcap:upper.get_ui();
            for(auto it=std::upper_bound(possible.begin(),possible.end(),lo);it!=possible.end() && *it<=hi;++it) {
                U p=*it;
                ++prime_trials;
                Z x=d*p-b;
                if(!mpz_divisible_p(F.get_mpz_t(),x.get_mpz_t()))continue;
                Z y=F/x;
                Z z=b+y;
                if(!mpz_divisible_p(z.get_mpz_t(),d.get_mpz_t()))continue;
                Z q=z/d;
                assert(q>p && s*(p+1)*(q+1)==2*n*p*q+6);
                ++integral;
                if(mpz_probab_prime_p(q.get_mpz_t(),40)>0) {
                    std::ofstream flag("ALERT-native.txt");
                    flag<<"a "<<a<<" B "<<B<<" p "<<p<<" q "<<q<<" integer "<<n*p*q<<"\n";
                    throw std::runtime_error("Candidate in ALERT-native.txt");
                }
            }
        }
    }
};

#ifndef ERDOS470_LIBRARY
int main(int argc,char**argv) {
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=2 && argc!=3) return 2;
    for(const auto& row:std::vector<std::vector<U>>{{27,40,5,7,30},{45,78,7,11,558}}) {
        U n=row[0],s=row[1],p=row[2],q=row[3],e=row[4],d=2*n-s;
        assert(d*p>s && d*q>s && (d*p-s)*(d*q-s)==2*n*s-d*e);
    }
    U ceiling=std::stoul(argv[1]);
    U above=argc==3?std::stoul(argv[2]):0;
    Search s(ceiling,above);
    s.prepare();
    for(const auto& row:s.rows)s.check(row);
    std::cout<<"small-prime ceiling "<<ceiling<<" prefix maximum above "<<above<<" exponent contexts "<<s.exponent_count
             <<" largest exponent revisited "<<s.maxa<<" penultimate prime trials "<<s.prime_trials
             <<" integral last primes before primality "<<s.integral<<"\n";
}
#endif
