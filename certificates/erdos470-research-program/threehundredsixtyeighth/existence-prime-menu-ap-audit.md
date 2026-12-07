# Independent prime-menu census

Rebuilt the menu using `existence-prime-menu-ap.cpp`, independent of the original segmented odd-integer sieve. For each A and each offset e∈{−2,2,4,8}, the base is A+12i+e with i≥15. For each ordinary prime p≥5 up to the square root of the largest possible candidate, independently mark the class i≡−(A+e)·12⁻¹ (mod p), starting no earlier than p². Every candidate is odd and nonzero mod 3, so 2 and 3 require no marking. Exact integer binary search bounds i by 3(12i)²+5A(12i)<A². Enumerate every 3-of-4 prime choice in increasing offset order.

There are no admissible indices at A=315; for A=1155 the only indices are 15,16,17 and no prime triple appears. At A=815634435 the maximum index is 12265811, k=147189732; 110419 k values give at least three primes, including 106972 exactly-three and 3447 four-prime menus. These yield 120760 ordered triples total.

Build and replay:

    g++ -O3 -std=c++17 -Wall -Wextra existence-prime-menu-ap.cpp -o /tmp/e470-existence-ap
    /tmp/e470-existence-ap > existence-prime-menu-ap.tsv 2> existence-prime-menu-ap.out
    cmp prime-menus.tsv existence-prime-menu-ap.tsv
    sha256sum prime-menus.tsv existence-prime-menu-ap.tsv

The two TSV files match byte-for-byte, each SHA-256 8926611aefba8c3d2d27a953d975e828f2b823ce953b174fd3ae6dbd9e48d396. This is a complete prime-menu audit only; the four-block hypotheses, terminal inversion and weirdness are separate.
