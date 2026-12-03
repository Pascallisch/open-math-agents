# Continuation through first prime 406,000

The product and successor searches excluded every first prime from 406,000 inclusive to 420,000 exclusive in the same fixed twelve-prime family. The 28 consecutive intervals of width 500 included 657 eligible first primes and 4,765,308 initial prime pairs. Combined with the preceding result, **406,000 ≤ a < 519,000** contains 5,316 eligible first primes, 21,495,355 initial prime pairs and zero solutions.

The two programs generated 362,629 and 378,875 candidate three-prime products respectively. Their independent split rules required individual consideration of 237,487,305 and 310,288,954 third-prime prefixes. All computations used exact integers. The four remaining primes have no imposed upper size. The bound applies to the fixed core 49,766,871, five further distinct primes, and excess six. [Original proof and implementations](README.md) · [Per-interval data](406000-420000.tsv)

Run both commands for each adjacent pair of endpoints recorded in the table.

    python -B search_products.py 406000 406500
    python -B continue_successors.py 406000 406500

Codex ran both implementations for Pascal Wallisch. Posca's adjoining assignment starts at 519,000. Erdős 470(i) remains open.
