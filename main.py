"""The Moon Finally Answers Back — entry program (make.fun, program/v1).

Writes the single-line entry text to /output/entry.txt (or the path in
MOON_ENTRY_OUTPUT, used for local test runs so parallel agents don't
clobber the shared /output/entry.txt).

The entry is a fixed string: deterministic by construction, no input,
no network, no randomness.
"""

import hashlib
import os
import sys

ENTRY = (
    "Four billion years of wishes, and not one of you ever wished on "
    "the Sun. He's the one with the day job \u2014 I just reflect his "
    "light and take the blame for the tides."
)

OUTPUT_PATH = os.environ.get("MOON_ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 240):
        print(f"gate fail: {len(text)} characters", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("gate fail: not a single clean line", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
