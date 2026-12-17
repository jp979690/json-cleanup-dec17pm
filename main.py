#!/usr/bin/env python3
# Revision: negative-id ordering re-tested before submission.
"""Entry for JSON Cleanup Sprint: One Program, Perfect Output.

The judged text is a Node.js 22 program, standard library
only: read a JSON array from stdin, keep the first record per
id, sort survivors by ascending numeric id, write them out
with every field preserved.
"""

import os

TEXT = """import fs from 'node:fs';

// Read the whole input; it is always one valid JSON array.
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// Keep the first record seen for each id, whatever follows.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric sort, so negative ids land before zero and positives.
const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);

process.stdout.write(JSON.stringify(cleaned) + '\\n');"""

assert len(TEXT) + 1 <= 1000


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
