#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

using Integer = std::int64_t;

bool represents(const std::vector<Integer>& coins, const std::vector<Integer>& prefix,
                int count, Integer amount) {
    if (amount == 0) return true;
    if (count == 0 || amount > prefix[count]) return false;
    const Integer last = coins[count - 1];
    if (last <= amount && represents(coins, prefix, count - 1, amount - last)) return true;
    return represents(coins, prefix, count - 1, amount);
}

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    const int limit = std::atoi(argv[1]);
    if (limit < 3 || limit % 2 == 0) return 1;
    std::vector<Integer> sigma(limit / 2 + 1);
    for (int a = 1; Integer(a) * a <= limit; a += 2) {
        for (int b = a; Integer(a) * b <= limit; b += 2) {
            sigma[Integer(a) * b / 2] += (a == b ? a : a + b);
        }
    }
    int eligible = 0, seeds = 0, hyperperfect = 0, coprime = 0;
    for (Integer n = 3; n <= limit; n += 2) {
        const Integer total = sigma[n/2], deficit = 2*n-total;
        if (deficit > 0 && deficit % 2 == 0 && total % deficit == 0 && total / deficit >= 2) {
            ++eligible;
            std::vector<Integer> coins;
            for (Integer a = 1; a*a <= n; a += 2) {
                if (n % a != 0) continue;
                if (a <= deficit) coins.push_back(a);
                if (a*a != n && n/a <= deficit) coins.push_back(n/a);
            }
            std::sort(coins.begin(), coins.end());
            std::vector<Integer> prefix(coins.size()+1);
            std::partial_sum(coins.begin(), coins.end(), prefix.begin()+1);
            if (!represents(coins, prefix, static_cast<int>(coins.size()), deficit)) {
                std::cout << "seed " << n << " " << deficit << " " << total/deficit << " " << total-deficit << "\n";
                ++seeds;
            }
        }
        if (total>n+1 && (n-1)%(total-n-1)==0) {
            const Integer k=(n-1)/(total-n-1);
            if (k<2) continue;
            ++hyperperfect;
            if (std::gcd(k+1,n)==1) ++coprime;
            if (k==2) std::cout << "ordinary-2-hyperperfect " << n << "\n";
        }
    }
    std::cout << "inclusive odd bound " << limit << " eligible " << eligible << " seeds " << seeds
              << " ordinary controls " << hyperperfect << " coprime-to-k-plus-one " << coprime << "\n";
}
