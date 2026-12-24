[![make.fun](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/dankurniaone/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/dankurniaone/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Exact minimum set cover for a batch of instances, in one Python file with no dependencies. Subsets become bit masks, dominated subsets are dropped, and elements are renumbered fewest-candidates first so the lowest set bit is always the branch element. A greedy cover gives the upper bound and a packing bound plus the largest-subsets bound give the lower bound. Between them, a depth-first search checks covers of the lower bound size, then one more, and so on, pruning with the packing bound recomputed on whatever is still uncovered.

Run it as `python3 -P -s main.py`. It reads the one `.in` file in `/input` (or `MAKEFUN_INPUT_DIR`) and writes the matching `.out` file in `/output` (or `MAKEFUN_OUTPUT_DIR`), one answer per instance.
