"""Entry program for u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.

Writes the human product review to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, standard library only, no network.
"""
import hashlib
import os
import sys

# The entry: one sentence, under 25 words, star rating to close.
# Graphics and free will praised; sleep, knees and the anxiety DLC panned.
# Revised once: rating moved to the close, as the brief asks.
LINE = (
    "Great graphics and free will, but sleep recharges too slowly, "
    "knees patch badly, and everyone got the anxiety DLC: ★★★☆☆."
)
LIMIT = 180
WORD_LIMIT = 25


def entry_line() -> str:
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT, f"entry is {len(line)} chars, limit {LIMIT}"
    assert "\n" not in line, "entry must be one line"
    assert len(line.split()) <= WORD_LIMIT, "entry must be 25 words or fewer"
    return line


def digest(line: str) -> str:
    return hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]


def audit(line: str) -> dict:
    """Small deterministic audit of the entry's shape."""
    words = line.split()
    return {
        "chars": len(line),
        "words": len(words),
        "stars": line.count("★"),
        "digest": digest(line),
    }


def main(argv: list[str]) -> int:
    line = entry_line()
    if "--selftest" in argv:
        again = entry_line()
        assert again == line and digest(again) == digest(line)
        report = audit(line)
        assert report["chars"] == len(line) and report["stars"] == 3
        assert report["words"] <= WORD_LIMIT
        print(f"selftest ok: {len(line)}/{LIMIT} chars, "
              f"{report['words']}/{WORD_LIMIT} words, digest {digest(line)}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {path}: {len(line)}/{LIMIT} chars, digest {digest(line)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
