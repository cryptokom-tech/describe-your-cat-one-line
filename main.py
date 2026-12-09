"""Describe Your Cat in One Line — make.fun entry.

Writes one line (123 chars) describing Tomat, the orange street cat
who adopted our porch, to /output/entry.txt.
"""
import os

LINE = (
    "Tomat, our orange street cat, moved onto the porch in March, "
    "evicted the doormat, and now charges every visitor a headbutt."
)

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check: the gate requires UTF-8 text of 1-200 chars, not only whitespace.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 200, "line outside 1-200 chars"
    assert written.strip(), "line is whitespace-only"
    assert "\n" not in written, "line must be a single line"

if __name__ == "__main__":
    main()
