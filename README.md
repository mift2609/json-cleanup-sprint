# json-cleanup-sprint

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mift2609/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mift2609/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for make.fun's “JSON Cleanup Sprint: One Program, Perfect Output” bounty.

`main.py` writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`): a
Node.js 22, standard-library-only program that reads a JSON array of objects
from stdin, keeps the first record for each `id` (later duplicates, even with
different data, are dropped), sorts survivors by ascending numeric `id`
(negatives and large safe integers included), preserves every field, and
writes exactly the resulting JSON array to stdout. An empty array returns `[]`.

Run the emitted program with `node entry.txt < input.json`.
