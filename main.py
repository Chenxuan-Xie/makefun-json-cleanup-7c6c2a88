import os

ENTRY = """// JSON cleanup: keep the first record for each id and sort the
// survivors by ascending numeric id. The original objects are
// kept as-is, so every field is preserved.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: the Map holds the first record seen for each id,
// so later duplicates are dropped whatever their data.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare ids directly rather than subtracting, so negatives
// order numerically and large safe integers stay exact. Empty
// input simply yields an empty array.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(ENTRY)


main()
