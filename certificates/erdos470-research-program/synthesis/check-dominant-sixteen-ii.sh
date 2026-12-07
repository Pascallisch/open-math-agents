#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")" && pwd)
bash "$root/check-local.sh" DominantSixteen.lean
