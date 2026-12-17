import os

PROGRAM = """// JSON cleanup: keep the first record per id, sort by numeric id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8").trim() || "[]");

// One pass: the first record seen for an id wins; later duplicates
// (even with different data) are dropped. Records are stored whole
// and untouched, so every field survives exactly as parsed; an
// empty array simply yields an empty Map and prints [].
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric ascending order. Comparing instead of subtracting keeps
// the sign exact for large safe-integer ids at either extreme.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PROGRAM)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
