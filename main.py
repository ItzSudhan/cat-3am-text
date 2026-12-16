"""Writes one 3 A.M. text from a cat to its human to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

TEXT = "Don't come downstairs. Everything is fine. The plant and I had words."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
