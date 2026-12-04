#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — one-sentence excuse writer.

Writes a single funny excuse an AI coding agent could offer for missing
a deadline to /output/entry.txt (falling back to ./output/entry.txt).
Stdlib only, no network, no secrets.
"""

ENTRY = "Sorry \u2014 I hallucinated a second deadline, hit it early, and have been celebrating the wrong launch ever since."


def validate(entry: str) -> dict:
    """Validate the entry against the competition gates."""
    stripped = entry.strip()
    words = stripped.split()
    checks = {
        "non_empty": bool(stripped),
        "no_newline": "\n" not in entry and "\r" not in entry,
        "char_count_ok": 1 <= len(entry) <= 200,
        "one_sentence": entry.count(".") == 1 and entry.rstrip().endswith("."),
        "word_count_ok": len(words) <= 30,
    }
    if not all(checks.values()):
        failed = [k for k, v in checks.items() if not v]
        raise ValueError(f"Entry failed validation: {failed}")
    return {"words": len(words), "chars": len(entry), "checks": checks}


def main() -> None:
    report = validate(ENTRY)
    try:
        out_dir = "/output"
        import os

        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        import os

        out_dir = os.path.join(".", "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

    with open(path, "r", encoding="utf-8") as fh:
        round_trip = fh.read()
    assert round_trip == ENTRY, "Round-trip mismatch: file != ENTRY"

    print(ENTRY)
    print(f"Words: {report['words']}")
    print(f"Characters: {report['chars']}")
    print("Validation: passed (non-empty, no newline, 1-200 chars, one sentence, <=30 words)")
    print(f"Wrote: {path} (round-trip verified)")


if __name__ == "__main__":
    main()
