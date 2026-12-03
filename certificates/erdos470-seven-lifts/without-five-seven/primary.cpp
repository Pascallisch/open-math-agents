#define main previous_two_range_main
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#include "../../erdos470-akron-six/remaining-27/two_range_snap.cpp"
#pragma GCC diagnostic pop
#undef main

int main(int argc, char** argv) {
    Two search;
    search.target = 7;
    search.first = 3;
    search.ps = {3, 11, 13};

    if (argc == 2 && std::string(argv[1]) == "--list") {
        search.prefixes();
        std::sort(search.caps.begin(), search.caps.end());
        for (size_t i = 0; i < search.caps.size(); ++i) {
            const auto& [upper, primes] = search.caps[i];
            std::cout << i;
            for (const auto prime : primes) std::cout << " " << prime;
            std::cout << " " << upper << "\n";
        }
        return 0;
    }
    if (argc != 1) return 2;
    search.sweep(7, 3, 0, ~0UL);
    return 0;
}
