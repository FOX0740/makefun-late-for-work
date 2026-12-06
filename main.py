"""One Line Only: The Late-for-Work Excuse — make.fun mini entry.

Writes the entry text to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib only.
"""

import os

TEXT = 'My alarm clock filed for early retirement this morning, and after last night, I honestly respect its decision.'


# Gate for this mini: /output/entry.txt must be 1-120 UTF-8 characters.
MAX_CHARS = 120


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS or not TEXT.strip():
        raise ValueError("entry text does not fit the 1-%d character gate" % MAX_CHARS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
