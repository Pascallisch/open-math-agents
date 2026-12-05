// Exhaust the two extra primes up to the finite ceiling by solving the row equations over F_3.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using Int = std::int64_t;
using Wide = __int128_t;
constexpr int V = 9018009;
constexpr int Y = 18034354;

int power(int n, int e, int mod) {
    int x = 1;
    for (; e; e /= 2, n = n*n%mod)
        if (e%2) x = x*n%mod;
    return x;
}

struct Row {
    int prime;
    int rhs;
    const std::vector<int>* log;
};

bool compatible(int r, int s, const std::vector<Row>& rows) {
    std::array<std::array<int,3>,2> basis{};
    for (const auto& row: rows) {
        int x = (*row.log)[r%row.prime], y = (*row.log)[s%row.prime];
        assert(x>=0 && y>=0);
        std::array<int,3> eq{x,y,row.rhs};
        bool inserted = false;
        for (int pivot=0; pivot<2; ++pivot) {
            int leading = eq[pivot];
            if (!leading) continue;
            if (!basis[pivot][pivot]) {
                for (int j=pivot; j<3; ++j)
                    basis[pivot][j]=eq[j]*leading%3;
                inserted=true;
                break;
            }
            for (int j=pivot; j<3; ++j)
                eq[j]=(eq[j]+(3-leading)*basis[pivot][j])%3;
        }
        if (!inserted && eq[2]) return false;
    }
    return true;
}

int main() {
    int total, nwin, cap;
    Int scale;
    std::cin >> total >> nwin >> scale >> cap;
    assert(total==4193 && nwin==3969 && cap==20 && scale==Int(1)<<32);
    std::vector<int> index(Y+1,-1);
    for (int i=0; i<total; ++i) {
        int p; std::cin >> p;
        assert(V<p && p<=10000000 && index[p]==-1);
        index[p]=i;
    }
    std::vector<bool> sieve(Y+1,true);
    for (int p=2; p*p<=Y; ++p)
        if (sieve[p])
            for (int j=p*p; j<=Y; j+=p) sieve[j]=false;
    std::vector<int> primes, next(Y+2,Y+1);
    for (int p=V+1; p<=Y; ++p)
        if (sieve[p]) primes.push_back(p);
    for (int i=Y; i>V; --i) next[i]=sieve[i] ? i : next[i+1];
    std::map<int,std::vector<int>> logtables;
    Int pairs=0, live=0, windows_with_pairs=0;
    for (int w=0; w<nwin; ++w) {
        int a,b,nrow;
        Int fl,fu;
        std::cin >> a >> b >> fl >> fu >> nrow;
        std::vector<Row> rows;
        for (int i=0; i<nrow; ++i) {
            int ell,c;
            std::cin >> ell >> c;
            if (!logtables.count(ell)) {
                assert(sieve[ell] && ell%3==1);
                std::vector<int> tab(ell,-1);
                int root=2;
                while ((root*root+root+1)%ell!=0) ++root;
                for (int k=1; k<ell; ++k) {
                    const int t=power(k,(ell-1)/3,ell);
                    assert(t==1 || t==root || t==root*root%ell);
                    tab[k]=t==1?0:(t==root?1:2);
                }
                logtables.emplace(ell,std::move(tab));
            }
            auto& tab=logtables.at(ell);
            assert(c>0 && c<ell);
            rows.push_back({ell,(3-tab[c])%3,&tab});
        }
        const Int before=pairs;
        for (int r:primes) {
            if ((Int(r)+1)*scale>2*fu) break;
            if (a<=index[r] && index[r]<b) continue;
            const Wide rr=Wide(r)*r;
            const Wide denom_lo=scale*rr-(Wide(fl)-scale)*(r+1);
            const Wide denom_hi=Int(r)*scale-fu;
            assert(denom_lo>0 && denom_hi>0);
            const Int bot=std::max<Int>(r+1,Wide(fl)*rr/denom_lo);
            const Int top=std::min<Int>(Y,Wide(fu)*(r-1)/denom_hi);
            if (bot>top) continue;
            for (int s=next[bot]; s<=top; s=next[s+1]) {
                if (a<=index[s] && index[s]<b) continue;
                if (pairs==0) {
                    auto planted=rows;
                    for (auto& row:planted)
                        row.rhs=(2*(*row.log)[r%row.prime]+(*row.log)[s%row.prime])%3;
                    assert(!planted.empty() && compatible(r,s,planted));
                    auto inconsistent=planted.front();
                    inconsistent.rhs=(inconsistent.rhs+1)%3;
                    planted.push_back(inconsistent);
                    assert(!compatible(r,s,planted));
                }
                ++pairs;
                if (compatible(r,s,rows)) {
                    std::cout << "SURVIVOR " << a << ' ' << b << ' ' << r << ' ' << s << '\n';
                    ++live;
                }
            }
        }
        windows_with_pairs += pairs>before;
    }
    assert(std::cin && pairs>0);
    std::cout << "finite prime ceiling " << Y << ", possible new primes " << primes.size()
              << ", windows with prime pairs " << windows_with_pairs << ", pairs " << pairs
              << ", consistent linear systems " << live << '\n';
    return live>0;
}
