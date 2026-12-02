"""Compare the direct one-pass verifier's output with the completed separate counts."""

import argparse
import re
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("result", type=Path)
    args = p.parse_args()
    text = args.result.read_text()
    groups = re.search(
        r"^primitive fixed-prefix/exponent groups (\d+)$", text, re.MULTILINE
    )
    assert groups and int(groups[1]) > 0
    assert re.search(
        r"^six-prime headers 52778354 exponent rows 228968379 clipped exponent rows 85$",
        text,
        re.MULTILINE,
    )
    tags = {
        int(tag): int(n)
        for tag, n in re.findall(
            r"^tag (\d+) small contribution \d+ large terms \d+ total (\d+)$",
            text,
            re.MULTILINE,
        )
    }
    assert tags == {6: 59687996401168, 0: 279389}
    assert re.search(r"^distinct integers 59687996121779$", text, re.MULTILINE)
    print(
        "Verified prime-pair and duplicate counts, archive cardinality, and primitivity."
    )


if __name__ == "__main__":
    main()
