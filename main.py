#!/usr/bin/env python3
"""Write the judged entry text: a short, fast Node CSV dedupe program.

The text is main.mjs. It reads /input/<id>.in and writes /output/<id>.out:
header once unchanged, exact duplicate data rows removed keeping the first
occurrence in original order, rows compared as whole lines, a single
trailing empty line ignored, every output line ending in a newline.

Design, in judge order: correctness first (header seeds the Set so it can
never repeat, one trailing empty line dropped, latin1 keeps every byte
exact with no decode cost), then speed (one read, one split, one pass, and
the Set-size trick so each row costs a single hash lookup instead of a
has()+add() pair; one join, one write), then leanness and clarity.
"""

import hashlib
import os

# Pinned so a changed entry text fails loudly instead of shipping silently.
EXPECTED_BYTES = 794
EXPECTED_SHA256 = "df812b335ae89fe7c7e5250697e01e7a9da52996e22acc9d731bc4b3cc665aee"

ENTRY = """// main.mjs - CSV dedupe in one read, one pass, one Set lookup per row.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';

const id = readdirSync('/input').find(f => f.endsWith('.in')).slice(0, -3);
// latin1 is byte-exact per line and skips UTF-8 decoding.
const lines = readFileSync(`/input/${id}.in`, 'latin1').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore a single trailing empty line

const seen = new Set();
const out = [];
for (const row of lines) {
  const n = seen.size;
  seen.add(row); // header first: printed once, never repeated
  if (seen.size !== n) out.push(row); // first occurrence, original order
}

mkdirSync('/output', { recursive: true });
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '', 'latin1');
"""


def main() -> None:
    data = ENTRY.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
