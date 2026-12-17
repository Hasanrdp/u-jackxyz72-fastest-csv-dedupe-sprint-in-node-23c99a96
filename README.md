# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Hasanrdp/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Hasanrdp/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty
[u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.py` writes `/output/entry.txt`: a 794-character Node program
(`main.mjs`) that deduplicates a CSV file from `/input/<id>.in` to
`/output/<id>.out`.

How it works, in the judge's order:

- **Correctness** — the header seeds the `Set`, so it is printed once and
  never repeated; exact duplicate data rows are removed keeping the first
  occurrence in original order; rows are compared as whole lines; a single
  trailing empty line is ignored; every output line ends in a newline.
  Reading as `latin1` keeps whole-line comparison byte-exact.
- **Speed** — one read, one split, one pass, and the Set-size trick gives
  each row a single hash lookup instead of a `has()` + `add()` pair; one
  join and one write. No dependencies.
- **Leanness / clarity** — 794 characters, named for what each step does,
  comments only where the why is not obvious.

Validated locally on 10 cases (duplicates, header-only, empty file, data
row equal to the header, empty rows, missing trailing newline, latin1
bytes, significant whitespace) — all pass; 1M rows dedupe in about 1.1s.
`main.py` pins the entry text by byte count and sha256 and asserts both
before writing.
