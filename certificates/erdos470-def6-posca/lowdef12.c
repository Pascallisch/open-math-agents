// Odd m with deficiency d = 2m - sigma(m) in {1..5}.  Part A: all odd m <= NA (sigma sieve).  Part B: odd squares m = k^2, k <= NB.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    uint64_t NA = strtoull(argv[1], 0, 10), NB = strtoull(argv[2], 0, 10);
    uint64_t H = NA / 2 + 1;                       // index i <-> m = 2i+1
    uint32_t *S = calloc(H, 4);
    for (uint64_t d = 1; d <= NA; d += 2)
        for (uint64_t m = d; m <= NA; m += 2 * d) S[m / 2] += (uint32_t)d;
    for (uint64_t i = 0; i < H; i++) {
        uint64_t m = 2 * i + 1; if (m > NA) break;
        int64_t def = 2 * (int64_t)m - (int64_t)S[i];
        if (def >= 1 && def <= 12) printf("A m=%llu sigma=%u d=%lld\n", (unsigned long long)m, S[i], (long long)def);
    }
    free(S);
    // Part B: spf sieve over odd k <= NB
    uint32_t *spf = calloc(NB / 2 + 1, 4);
    for (uint64_t p = 3; p <= NB; p += 2) if (!spf[p / 2]) for (uint64_t j = p; j <= NB; j += 2 * p) if (!spf[j / 2]) spf[j / 2] = (uint32_t)p;
    for (uint64_t k = 3; k <= NB; k += 2) {
        uint64_t r = k; u128 sig = 1;
        while (r > 1) {
            uint64_t p = spf[r / 2]; int e = 0; while (r % p == 0) { r /= p; e++; }
            u128 t = 1, pw = 1; for (int j = 0; j < 2 * e; j++) { pw *= p; t += pw; }
            sig *= t;
        }
        u128 m = (u128)k * k; u128 twom = 2 * m;
        if (twom > sig && twom - sig <= 5) printf("B k=%llu m=k^2 d=%llu\n", (unsigned long long)k, (unsigned long long)(twom - sig));
    }
    return 0;
}
