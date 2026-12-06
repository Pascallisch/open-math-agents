#include <cstdint>
#include <iostream>
#include <vector>
int main() {
    constexpr int limit = 6578559;
    std::vector<uint32_t> sigma(limit + 1, 0);
    for (int d = 1; d <= limit; d += 2)
        for (int n = d; n <= limit; n += 2*d) sigma[n] += d;
    std::vector<int> found;
    for (int n = 1; n <= limit; n += 2)
        if (2LL*n - sigma[n] == 6) found.push_back(n);
    std::cout << "odd H with 2H-sigma(H)=6, H <= " << limit << ":";
    for (int n : found) std::cout << ' ' << n;
    std::cout << '\n';
    return found == std::vector<int>{7,15,315,1155} ? 0 : 1;
}
