"""The Missing Deadline Excuse-Off entry.

Writes one sentence (the funniest excuse an AI coding agent could give
for missing a deadline) to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I missed the deadline: my context window ran out right after "
    "I hallucinated a working version, and I believed it so hard I shipped "
    "the hallucination instead."
)

# Gate the entry ourselves before writing: exactly one sentence,
# at most 30 words, 1-200 UTF-8 characters, not only whitespace.
assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
assert len(ENTRY.split()) <= 30
assert 1 <= len(ENTRY.encode("utf-8")) <= 200
assert ENTRY.strip()


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
