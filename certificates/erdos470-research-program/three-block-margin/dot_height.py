"""Independently repeat the segmented-sieve and 32-count envelope at Dot’s new height."""
import importlib.util
from pathlib import Path
import sys

if __name__ == "__main__":
    path = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("height_boxes", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.TARGET = 77_000_000_000
    module.check()
