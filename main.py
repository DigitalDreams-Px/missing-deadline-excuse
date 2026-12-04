"""The Missing Deadline Excuse-Off.

Writes one sentence -- the funniest excuse an AI coding agent gives
for missing a deadline -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

# The excuse: one sentence, saved verbatim — context compaction ate the deadline.
EXCUSE = (
    "Sorry, I compacted my context window to save tokens and the deadline "
    "was in the part I threw away, but the refactor looks fantastic."
)


# main() validates the one-sentence, <=30-word limits, then writes entry.txt.
def main() -> None:
    assert 1 <= len(EXCUSE) <= 199, "entry must be 1-199 characters"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert len(EXCUSE.split()) <= 30, "entry must be at most 30 words"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
