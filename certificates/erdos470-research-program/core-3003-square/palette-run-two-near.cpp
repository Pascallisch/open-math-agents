// Enumerate by two-coordinate monotonicity of certified logarithm weights.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using Large = __int128_t;
using Weight = std::int64_t;
constexpr int V = 9018009, Y = 18034354, X = 22022, min_rank = 410, max_rank = 818;
constexpr int gap = 2000;
constexpr Large scale = Large(4000000000000000000LL) * 10000000;
constexpr Large v_cube = Large(V) * V * V;

Large logarithm(int p, int terms) {
    Large base = 1, lower = 0;
    for (int j = 1; j <= terms; ++j) {
        base *= p;
        lower += scale / (j * base);
    }
    assert(scale < (terms + 1) * base * (p - 1));
    return lower;
}

Large defect_margin(int rank) {
    // -log(1-D) < rank / (V^3-rank).
    return 1 + (scale * rank) / (v_cube - rank);
}

std::vector<int> palette() {
    std::vector<bool> sieve(Y + 1, true);
    for (int p = 2; p * p <= Y; ++p)
        if (sieve[p])
            for (int j = p * p; j <= Y; j += p) sieve[j] = false;
    std::vector<int> primes;
    for (int j = V + 1; j <= Y; ++j) if (sieve[j]) primes.push_back(j);
    return primes;
}

int main() {
    const auto primes = palette();
    const int n = primes.size();
    std::vector<Weight> w(n);
    std::vector<Large> prefix(n + 1);
    std::vector<int> stop(n);
    std::vector<Weight> pair_before(n + 1), pair_after(n + 1);
    int first = 0, after = 0;
    for (int i = 0; i < n; ++i) {
        w[i] = Weight(logarithm(primes[i], 3));
        assert(w[i] > 0 && (!i || w[i-1] > w[i]));
        prefix[i+1] = prefix[i] + w[i];
        while (primes[i] - primes[first] > gap) ++first;
        pair_before[i+1] = pair_before[i] + i - first;
        while (after < n && primes[after] - primes[i] <= gap) ++after;
        stop[i] = after;
    }
    for (int i = n-1; i >= 0; --i)
        pair_after[i] = pair_after[i+1] + stop[i] - i - 1;
    assert(pair_before[n] == pair_after[0] && 2 * Large(w.front()) < INT64_MAX);
    std::vector<Weight> sum_before(n+2), sum_after(n+2);
    for (int i = 0; i <= n; ++i) {
        sum_before[i+1] = sum_before[i] + pair_before[i];
        sum_after[i+1] = sum_after[i] + pair_after[i];
    }
    Weight runs = 0, placements = 0, selected_runs = 0, raw_hits = 0, fresh_hits = 0;
    const Large level = logarithm(X, 6);
    const auto desc = std::greater<Weight>();
    for (int length = min_rank-2; length <= max_rank-2; ++length) {
        const int rank = length+2;
        runs += n - length + 1;
        // No permitted two-prime pair can straddle a full run.
        placements += sum_before[n-length+1] + (sum_after[n+1] - sum_after[length]);
        // The true scaled weight differs from its stored value by <4 per prime
        // and <7 at the prescribed level. Select run sums with outward padding.
        const Large full_low = level - 4 * rank;
        const Large full_high = level + 7 + defect_margin(rank);
        const Large min_win = full_low - w[0] - w[1];
        const Large max_win = full_high - w[n-2] - w[n-1];
        auto win = [&](int i) {return prefix[i+length] - prefix[i];};
        int a = 0, b = n-length+1;
        while (a < b) {
            int i = a + (b-a)/2;
            if (win(i) > max_win) a=i+1; else b=i;
        }
        for (int start=a; start+length <= n && win(start) >= min_win; ++start) {
            ++selected_runs;
            int end = start+length;
            assert(primes[end-1] - primes[start] > gap);
            Weight lo = Weight(full_low - win(start)), hi = Weight(full_high - win(start));
            assert(lo >= 0 && hi > 0);
            // q must have 2 w(q)<=hi; p must have 2 w(p)>=lo.
            int min_q = std::lower_bound(w.begin(),w.end(),hi/2,desc) - w.begin();
            int max_p = std::upper_bound(w.begin(),w.end(),(lo+1)/2,desc) - w.begin();
            if (min_q == n) continue;
            int min_p = std::lower_bound(primes.begin(),primes.end(),primes[min_q]-gap) - primes.begin();
            for (int pi=min_p; pi<max_p; ++pi) {
                int low_q = std::max(pi+1,min_q), high_q = stop[pi];
                if (low_q >= high_q) continue;
                auto it = std::lower_bound(w.begin()+low_q,w.begin()+high_q,hi-w[pi],desc);
                for (; it != w.begin()+high_q && *it >= lo-w[pi]; ++it) {
                    ++raw_hits;
                    const int qi=it-w.begin();
                    if ((start<=pi && pi<end) || (start<=qi && qi<end)) continue;
                    ++fresh_hits;
                    std::cout<<start<<" "<<length<<" "<<primes[start]<<" "<<primes[end-1]
                             <<" "<<primes[pi]<<" "<<primes[qi]<<"\n";
                }
            }
        }
    }
    // Also certify the straddling-pair argument for runs rejected by the window.
    for (int i = 0; i + min_rank-3 < n; ++i)
        assert(primes[i+min_rank-3] - primes[i] > gap);
    std::cerr<<"primes "<<n<<" endpoints "<<primes.front()<<" "<<primes.back()
             <<"\nclose prime pairs "<<pair_before[n]<<"\nrun lengths "<<min_rank-2<<" "
             <<max_rank-2<<"\nruns "<<runs<<"\nfresh labeled placements "<<placements
             <<"\nrun windows "<<selected_runs<<"\nlog hits "<<raw_hits
             <<"\nfresh log hits "<<fresh_hits<<"\n";
}
