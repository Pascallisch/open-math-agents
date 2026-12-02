// Reproduce with g++ -O3 -std=c++17 min_excess_check.cpp -lgmpxx -lgmp -o check && ./check
// The search proves the minimum positive sigma(n)-2n among odd squarefree n
// with gcd(n,sigma(n))=1 and at most 25 distinct prime factors.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <set>
#include <vector>
#include <gmpxx.h>

struct Filter {
    std::vector<int> primes;
    explicit Filter(int bound) {
        std::vector<bool> composite(bound+1);
        for (int p=3; p<=bound/p; p+=2) {
            if (composite[p]) continue;
            for (int j=p*p; j<=bound; j+=2*p) composite[j]=true;
        }
        for (int p=3; p<=bound; p+=2)
            if (!composite[p]) primes.push_back(p);
        sentinel=bound;
    }
    int sentinel;
    std::size_t next(std::size_t i, const mpz_class& m, const mpz_class& s) const {
        while (i<primes.size()) {
            unsigned long p=primes[i];
            if (mpz_gcd_ui(nullptr,m.get_mpz_t(),p+1)==1 && !mpz_divisible_ui_p(s.get_mpz_t(),p)) return i;
            ++i;
        }
        throw std::out_of_range("sieve too short for prefix");
    }
};

const mpz_class threshold("464833381567011058903344370894637846");
struct Search {
    const Filter& sieve;
    std::uint64_t calls=0, intervals=0, trials=0, candidates=0;
    mpz_class minPrefix=0;
    std::uint64_t smallExcessOddQ=0;
    void report(mpz_class& current, const mpz_class& value) {
        if (value<threshold) throw std::logic_error("unresolved nondeficient prefix");
        if (current==0 || value<current) current=value;
    }
    void pair(const mpz_class& m, const mpz_class& s, int last) {
        // For n=m*p*q and d=2m-s, excess E=s(p+1)-(dp-s)q.
        // If dp>s then (dp-s)^2 < (dp-s)(dq-s) = s^2+d(s-E).
        // A positive E is even. The same upper bound on p also covers dp<=s.
        mpz_class d=2*m-s, r=s*s+d*(s-2), root;
        if (r<=0) return;
        mpz_sqrt(root.get_mpz_t(),r.get_mpz_t());
        mpz_class bound=(s+root)/d;
        if (bound<=last) return;
        if (bound>sieve.sentinel) throw std::out_of_range("extend sieve to "+bound.get_str());
        ++intervals;
        auto i=std::upper_bound(sieve.primes.begin(),sieve.primes.end(),last);
        const int limit=bound.get_si();
        mpz_class a,b,q,e;
        for (; i!=sieve.primes.end() && *i<=limit; ++i) {
            int p=*i;
            ++trials;
            if (mpz_gcd_ui(nullptr,m.get_mpz_t(),p+1)!=1 || mpz_divisible_ui_p(s.get_mpz_t(),p)) continue;
            a=d*p-s;
            b=s*(p+1);
            if (a<=0) {
                report(minPrefix,b);
                continue;
            }
            q=(b-1)/a;
            if (mpz_even_p(q.get_mpz_t())) --q;
            if (q<=p) continue;
            ++candidates;
            e=b-a*q;
            while (e<threshold && q>p) {
                ++smallExcessOddQ;
                mpz_class g, mp=m*p, next=q+1;
                mpz_gcd(g.get_mpz_t(),mp.get_mpz_t(),next.get_mpz_t());
                if(g==1) mpz_gcd(g.get_mpz_t(),b.get_mpz_t(),q.get_mpz_t());
                if(g==1 && (q>sieve.sentinel || std::binary_search(sieve.primes.begin(),sieve.primes.end(),q.get_si()))) {
                    // Every q beyond the sieve is retained, including composites.
                    throw std::logic_error("possible smaller excess " + e.get_str());
                }
                q-=2;
                e+=2*a;
            }
        }
    }
    void rec(const mpz_class& m, const mpz_class& s, std::size_t start, int left) {
        ++calls;
        if (left==2) {
            pair(m,s,start?sieve.primes[start-1]:1);
            return;
        }
        std::vector<std::size_t> eligible(left);
        std::size_t j=start;
        mpz_class den=1,num=1;
        for (auto& idx:eligible) {
            idx=sieve.next(j,m,s);
            j=idx+1;
            den*=sieve.primes[idx];
            num*=sieve.primes[idx]+1;
        }
        // The window gives an upper bound on the abundancy of every continuation.
        int head=0;
        while (s*num>2*m*den) {
            std::size_t idx=eligible[head];
            int p=sieve.primes[idx];
            mpz_class mm=m*p, ss=s*(p+1);
            if (ss<2*mm) rec(mm,ss,idx+1,left-1);
            // With at least one factor t>1 left, sigma(t)>=t+1; a
            // nondeficient prefix mm therefore forces final excess >=2mm.
            else report(minPrefix,2*mm);
            den/=p;
            num/=(p+1);
            idx=sieve.next(j,m,s);
            j=idx+1;
            eligible[head]=idx;
            head=(head+1)%left;
            den*=sieve.primes[idx];
            num*=sieve.primes[idx]+1;
        }
    }
};

int main() {
    Filter sieve(241302800);
    const std::vector<int> factors={5,7,11,17,23,31,37,47,53,71,103,107,113,127,151,157,163,173,191,193,227,311};
    mpz_class n=1, sigma=1, g;
    int previous=1;
    for (int p:factors) {
        if (p<=previous || !std::binary_search(sieve.primes.begin(),sieve.primes.end(),p))
            throw std::logic_error("invalid witness factor");
        previous=p;
        n*=p;
        sigma*=p+1;
    }
    mpz_gcd(g.get_mpz_t(),n.get_mpz_t(),sigma.get_mpz_t());
    if (g!=1 || sigma-2*n!=threshold || factors.size()>25) throw std::logic_error("invalid witness");
    // Their complement among the proper divisors sums to n.
    std::set<mpz_class> chosen;
    mpz_class total=0;
    for (const char* raw:{"464370679184887044090662994972269083","462492262833826177152972835667945",
                          "210111963753841992294683994301","7326417106491686134578437",
                          "17687010792534255469","33628980989681","752763655","113645","37","5593"}) {
        mpz_class v(raw);
        if (v<=0 || v>=n || n%v!=0 || !chosen.insert(v).second)
            throw std::logic_error("invalid divisor certificate");
        total+=v;
    }
    if (total!=threshold) throw std::logic_error("invalid divisor sum");
    std::cout<<"Witness n = "<<n<<" with excess "<<threshold<<"\n";
    std::cout<<"k prefixes intervals penultimate_primes positive_pairs lower_bound_for_nondeficient_prefixes smaller_odd_completions_tested\n";
    // k=0 gives n=1. For k=1, sigma(p)=p+1<2p.
    for (int k=2;k<=25;++k) {
        Search search{sieve};
        search.rec(1,1,0,k);
        std::cout<<k<<" "<<search.calls<<" "<<search.intervals<<" "
                 <<search.trials<<" "<<search.candidates<<" "<<search.minPrefix<<" "<<search.smallExcessOddQ<<std::endl;

    }
}
