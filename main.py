import os

ENTRY = """// JSON cleanup: keep the first record for each id, then sort
// the survivors by ascending numeric id, fields untouched.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: the Map holds the first record seen for each id,
// so later duplicates are dropped whatever their data.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);

process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(ENTRY)


main()
