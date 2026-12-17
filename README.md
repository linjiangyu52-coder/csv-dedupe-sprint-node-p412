# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/linjiangyu52-coder/csv-dedupe-sprint-node-p412/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/linjiangyu52-coder/csv-dedupe-sprint-node-p412/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun competition
[Fastest CSV Dedupe Sprint in Node](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.py` writes the entry text to `/output/entry.txt`: one short Node
program (`main.mjs`) that reads a CSV file from `/input/<id>.in` and writes
the deduplicated CSV to `/output/<id>.out` — header printed once unchanged,
exact duplicate data rows removed keeping the first occurrence in original
order, rows compared as whole lines, a single trailing empty line ignored,
every output line ending in a newline.

Design: one read, one `indexOf` scan over the raw text, one `Set` probe per
row (size-change trick, so no second lookup), `latin1` so bytes pass through
with no UTF-8 decode, and a single joined write.
